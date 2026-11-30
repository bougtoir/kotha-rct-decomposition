#!/usr/bin/env python3
"""KOTHA R1 confirmatory simulation (protocol: R1/docs/simulation_protocol_R1.md)."""
import os, sys, json, itertools, argparse, time
import numpy as np, pandas as pd
from scipy.special import expit, logit
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kotha_borrow as kb

R1 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(R1, 'results')
P_R, P_U, PI_T = 0.10, 0.30, 0.25
K_R, K_O, N_O, N_OU, TAU_R, TAU_O, DEFF = 4, 5, 5000, 3000, 0.05, 0.05, 1.5
MCID = 0.85
TAU, LOGTAU = kb.tau_grid(scale=0.5, n=41, upper=2.0)
NPP_ALPHAS = np.linspace(0.05, 1.0, 20)
METHODS = ['RCT-only', 'Fixed PP a=0.3', 'Always-borrow a=1', 'NPP a~U(0,1)', 'Robust MAP w=0.5',
           'KOTHA (predictive conflict)', 'KOTHA (mean-based conflict)', 'Obs-only']


def scenarios():
    out = []
    for th, d, b, po, n in itertools.product([np.log(0.8), 0.0], [0.0, -0.4], [0.0, -0.10, -0.25], [0.25, 0.60], [400, 2500]):
        thR = th - PI_T * d
        out.append(dict(set='main', theta0=th, delta=d, obs_bias=b, pi_O=po, n_arm=n, rct_U=0.0, thR=thR, thU=thR + d,
                        target=th, obs_report='mix', relevance=False,
                        valid=(b == 0.0) and (d == 0.0 or po == PI_T)))
    for sub, rU, d in [('U-a precision', 0.10, 0.0), ('U-b mismatch', 0.0, 0.0), ('U-c mismatch+HTE', 0.0, -0.4)]:
        for th, b in itertools.product([np.log(0.8), 0.0], [0.0, -0.10, -0.25]):
            out.append(dict(set='underserved', sub=sub, theta0=th, delta=d, obs_bias=b, pi_O=0.60, n_arm=2500, rct_U=rU,
                            thR=th, thU=th + d, target=th + d, obs_report='U', relevance=rU > 0, valid=(b == 0.0)))
    for i, s in enumerate(out):
        s['scenario'] = i
    return out


def var_logor(n, pc, lor):
    pt = expit(logit(pc) + lor)
    return 1 / (n * pc) + 1 / (n * (1 - pc)) + 1 / (n * pt) + 1 / (n * (1 - pt))


def gen(rng, s):
    yR, sR = [], []
    for _ in range(K_R):
        u = rng.normal(0, TAU_R)
        et = ec = 0; n = s['n_arm']
        nU = int(round(n * s['rct_U'])); nRr = n - nU
        for nn, pc, th in [(nRr, P_R, s['thR']), (nU, P_U, s['thU'])]:
            if nn == 0:
                continue
            ec += rng.binomial(nn, pc); et += rng.binomial(nn, expit(logit(pc) + th + u))
        cc = 0.5 if min(et, ec, n - et, n - ec) == 0 else 0.0
        a, b_, c, d = et + cc, n - et + cc, ec + cc, n - ec + cc
        yR.append(np.log(a * d / (b_ * c))); sR.append(np.sqrt(1 / a + 1 / b_ + 1 / c + 1 / d))
    yE, sE = [], []
    for _ in range(K_O):
        if s['obs_report'] == 'mix':
            th = (1 - s['pi_O']) * s['thR'] + s['pi_O'] * s['thU']
            pc = (1 - s['pi_O']) * P_R + s['pi_O'] * P_U
            v = var_logor(N_O, pc, th) * DEFF
        else:
            th = s['thU']; v = var_logor(N_OU, P_U, th) * DEFF
        sd = np.sqrt(v)
        yE.append(th + s['obs_bias'] + rng.normal(0, TAU_O) + rng.normal(0, sd)); sE.append(sd)
    return np.array(yR), np.array(sR), np.array(yE), np.array(sE)


def fit_all(yR, sR, yE, sE, relevance):
    kw = dict(tau=TAU, logtau=LOGTAU)
    res = {}
    def summ(mix):
        m, v = mix.moments(); lo, hi = mix.quantile([0.025, 0.975], iters=45)
        return m, lo, hi, float(mix.cdf(0.0)[0]), v
    ext = kb.external_summary(yE, sE) if False else None
    mixE, _, _, twE = kb.posterior_mu(yE, sE, [(0.0, 0.0, kb.VAGUE_SD ** 2)], **kw)
    mE, vE = mixE.moments(); ext = {'m_E': mE, 'V_E': vE, 'T2_E': float(np.sum(twE * TAU ** 2))}
    m0, *_ = kb.rct_only(yR, sR, **kw); r0 = summ(m0); res['RCT-only'] = r0 + (np.nan,)
    m, *_ = kb.fixed_power_prior(yR, sR, ext, 0.3, **kw); res['Fixed PP a=0.3'] = summ(m) + (0.3,)
    m, *_ = kb.fixed_power_prior(yR, sR, ext, 1.0, **kw); res['Always-borrow a=1'] = summ(m) + (1.0,)
    comps = [(-np.log(len(NPP_ALPHAS)), ext['m_E'], ext['V_E'] / a) for a in NPP_ALPHAS]
    m, cw, *_ = kb.posterior_mu(yR, sR, comps, **kw); res['NPP a~U(0,1)'] = summ(m) + (float(np.sum(cw * NPP_ALPHAS)),)
    m, cw, *_ = kb.robust_map(yR, sR, ext, w_vague=0.5, **kw); rmap = summ(m) + (float(cw[0]),); res['Robust MAP w=0.5'] = rmap
    dl = kb.dersimonian_laird(yR, sR)
    info = (1 / dl['se'] ** 2) / kb.required_information(MCID)
    cp = kb.compatibility(r0[0], r0[4], ext)['p']
    cpm = kb.compatibility(r0[0], r0[4], dict(ext, T2_E=0.0))['p']
    _, bor = kb.kotha_decision(info, relevance, cp); res['KOTHA (predictive conflict)'] = (rmap if bor else r0[:5] + (np.nan,)) + (bor,)
    _, bor2 = kb.kotha_decision(info, relevance, cpm); res['KOTHA (mean-based conflict)'] = (rmap if bor2 else r0[:5] + (np.nan,)) + (bor2,)
    res['Obs-only'] = summ(mixE) + (np.nan,)
    return res, info, cp, cpm


def run(n_reps, only=None, out_tag='R1'):
    sc = scenarios()
    if only is not None:
        sc = [s for s in sc if s['scenario'] in only]
    rows = []; t0 = time.time()
    for s in sc:
        rng = np.random.default_rng(20261122 + s['scenario'])
        for r in range(n_reps):
            yR, sR, yE, sE = gen(rng, s)
            res, info, cp, cpm = fit_all(yR, sR, yE, sE, s['relevance'])
            for meth, v in res.items():
                rows.append({'scenario': s['scenario'], 'rep': r, 'method': meth, 'est': v[0], 'lo': v[1], 'hi': v[2],
                             'p_benefit': v[3], 'strength': v[5] if len(v) > 5 and not isinstance(v[5], bool) else np.nan,
                             'borrowed': v[6] if len(v) > 6 else (v[5] if isinstance(v[5], (bool, np.bool_)) else np.nan),
                             'info_fraction': info, 'conflict_p_pred': cp, 'conflict_p_mean': cpm})
        print(f"scenario {s['scenario']} done ({time.time()-t0:.0f}s)", flush=True)
    raw = pd.DataFrame(rows)
    scdf = pd.DataFrame(sc)
    return raw, scdf


def performance(raw, scdf):
    out = []
    for (sid, meth), g in raw.groupby(['scenario', 'method']):
        s = scdf.set_index('scenario').loc[sid]; th = s['target']; n = len(g)
        e = g.est.values; err = e - th
        bias = err.mean(); empse = e.std(ddof=1); rmse = np.sqrt(np.mean(err ** 2))
        cov = np.mean((g.lo <= th) & (g.hi >= th)); width = np.mean(g.hi - g.lo)
        rej = np.mean(g.p_benefit > 0.975)
        row = dict(scenario=sid, method=meth, n_reps=n, bias=bias, bias_mcse=empse / np.sqrt(n), empSE=empse,
                   empSE_mcse=empse / np.sqrt(2 * (n - 1)), rmse=rmse,
                   rmse_mcse=np.std(err ** 2, ddof=1) / (2 * rmse * np.sqrt(n)), coverage=cov, coverage_mcse=np.sqrt(cov * (1 - cov) / n),
                   width=width, width_mcse=np.std(g.hi - g.lo, ddof=1) / np.sqrt(n), rejection=rej, rejection_mcse=np.sqrt(rej * (1 - rej) / n),
                   mean_strength=np.nanmean(g.strength.astype(float)) if g.strength.notna().any() else np.nan)
        if meth.startswith('KOTHA'):
            bor = g.borrowed.astype(bool).values
            row['p_borrow'] = bor.mean()
            row['decision_correct'] = np.mean(bor == bool(s['valid']))
        out.append(row)
    perf = pd.DataFrame(out).merge(scdf, on='scenario')
    return perf


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--reps', type=int, default=1000); ap.add_argument('--smoke', action='store_true')
    a = ap.parse_args()
    if a.smoke:
        raw, scdf = run(3, only=[0, 47, 60]); print(performance(raw, scdf)[['scenario', 'method', 'bias', 'coverage']].head(8)); sys.exit(0)
    raw, scdf = run(a.reps)
    os.makedirs(RES, exist_ok=True)
    raw.to_csv(os.path.join(RES, 'simulation_raw_R1.csv.gz'), index=False, compression='gzip')
    scdf.to_csv(os.path.join(RES, 'simulation_scenarios_R1.csv'), index=False)
    perf = performance(raw, scdf); perf.to_csv(os.path.join(RES, 'simulation_performance_R1.csv'), index=False)
    print('done', len(raw))
