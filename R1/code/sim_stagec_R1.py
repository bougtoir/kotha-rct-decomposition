#!/usr/bin/env python3
"""Gate 3 Stage C targeted validation (protocol: docs/gate3/stage_c_protocol_R1.md)."""
import os, sys, itertools, time
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kotha_borrow as kb
import simulation_R1 as S

RES = S.RES
NCO_MARGIN, CASEMIX_TOL, Z90 = 0.10, 0.15, 1.6448536269514722
METHODS = ['RCT-only', 'Fixed PP a=0.3', 'Robust MAP w=0.5', 'KOTHA without Stage C', 'KOTHA with Stage C',
           'KOTHA with Stage C (NCO only)', 'Robust MAP + Stage C']


def scenarios():
    out = []
    for cfg, b, rho, n, th in itertools.product(['M', 'X', 'U'], [0.0, -0.10, -0.25], [1.0, 0.5], [200, 2500], [np.log(0.8), 0.0]):
        d = -0.4
        if cfg == 'U':
            s = dict(thR=th, thU=th + d, target=th + d, rct_U=0.10, obs_report='U', pi_O=1.0, pi_target=1.0, relevance=True, valid=b == 0.0)
        else:
            po = S.PI_T if cfg == 'M' else 0.60
            thR = th - S.PI_T * d
            s = dict(thR=thR, thU=thR + d, target=th, rct_U=0.0, obs_report='mix', pi_O=po, pi_target=S.PI_T, relevance=False,
                     valid=(b == 0.0) and cfg == 'M')
        s.update(cfg=cfg, obs_bias=b, rho=rho, n_arm=n, theta0=th, delta=d)
        out.append(s)
    for i, s in enumerate(out):
        s['scenario'] = i
    return out


def stage_c(rng, s, sE):
    z = s['rho'] * s['obs_bias'] + rng.normal(0, np.sqrt(sE ** 2 + S.TAU_O ** 2))
    w = 1 / (sE ** 2 + S.TAU_O ** 2); zb = np.sum(w * z) / np.sum(w); se = np.sqrt(1 / np.sum(w))
    nco_ok = (zb - Z90 * se > -NCO_MARGIN) and (zb + Z90 * se < NCO_MARGIN)
    mix_ok = abs(s['pi_O'] - s['pi_target']) <= CASEMIX_TOL
    return bool(nco_ok), bool(nco_ok and mix_ok), zb


def fit(yR, sR, yE, sE, s, c_nco, c_full):
    kw = dict(tau=S.TAU, logtau=S.LOGTAU)
    summ = lambda mix: (lambda m_v, q: (m_v[0], q[0], q[1], float(mix.cdf(0.0)[0])))(mix.moments(), mix.quantile([0.025, 0.975], iters=45))
    mixE, _, _, twE = kb.posterior_mu(yE, sE, [(0.0, 0.0, kb.VAGUE_SD ** 2)], **kw)
    mE, vE = mixE.moments(); ext = {'m_E': mE, 'V_E': vE, 'T2_E': float(np.sum(twE * S.TAU ** 2))}
    m0, *_ = kb.rct_only(yR, sR, **kw); r0 = summ(m0); v0 = m0.moments()[1]
    res = {'RCT-only': r0 + (False,)}
    m, *_ = kb.fixed_power_prior(yR, sR, ext, 0.3, **kw); res['Fixed PP a=0.3'] = summ(m) + (True,)
    m, *_ = kb.robust_map(yR, sR, ext, w_vague=0.5, **kw); rm = summ(m); res['Robust MAP w=0.5'] = rm + (True,)
    dl = kb.dersimonian_laird(yR, sR); info = (1 / dl['se'] ** 2) / kb.required_information(S.MCID)
    cp = kb.compatibility(r0[0], v0, ext)['p']
    _, bor = kb.kotha_decision(info, s['relevance'], cp)
    for lab, ok in [('KOTHA without Stage C', bor), ('KOTHA with Stage C', bor and c_full), ('KOTHA with Stage C (NCO only)', bor and c_nco),
                    ('Robust MAP + Stage C', c_full)]:
        res[lab] = (rm if ok else r0) + (bool(ok),)
    return res, info, cp


def run(n_reps=1000):
    rows = []; t0 = time.time(); sc = scenarios()
    for s in sc:
        rng = np.random.default_rng(20261122 + 1000 + s['scenario'])
        for r in range(n_reps):
            yR, sR, yE, sE = S.gen(rng, s)
            c_nco, c_full, zb = stage_c(rng, s, sE)
            res, info, cp = fit(yR, sR, yE, sE, s, c_nco, c_full)
            for meth, v in res.items():
                rows.append(dict(scenario=s['scenario'], rep=r, method=meth, est=v[0], lo=v[1], hi=v[2], p_benefit=v[3], borrowed=v[4],
                                 info_fraction=info, conflict_p=cp, nco_pooled=zb, stagec_nco=c_nco, stagec_full=c_full))
        print(f"scenario {s['scenario']} done ({time.time() - t0:.0f}s)", flush=True)
    return pd.DataFrame(rows), pd.DataFrame(sc)


if __name__ == '__main__':
    raw, scdf = run()
    raw.to_csv(os.path.join(RES, 'stagec_raw_R1.csv.gz'), index=False)
    scdf.to_csv(os.path.join(RES, 'stagec_scenarios_R1.csv'), index=False)
