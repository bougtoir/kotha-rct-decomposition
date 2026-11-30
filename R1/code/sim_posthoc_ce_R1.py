#!/usr/bin/env python3
"""POST HOC sensitivity (not in the confirmatory protocol; added at Gate 2B, author decision A-5).

Adds a common-effect (tau = 0) Bayesian RCT-only comparator, fitted to the SAME simulated data sets
as the confirmatory run (same generator, same per-scenario seeds 20261122 + scenario). The data
generator draws all random numbers before any fitting and no estimator uses the RNG, so data sets
are regenerated exactly; this is verified against the stored RE RCT-only estimates.
Borrowing methods are NOT re-fitted; their stored estimates are re-compared against the CE comparator.
"""
import os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kotha_borrow as kb
import simulation_R1 as sim

RES, TAB = sim.RES, os.path.join(sim.R1, 'tables')
CE_TAU, CE_LOGTAU = kb.tau_grid(kind='zero')
NAME = 'RCT-only common-effect (post hoc)'


def main(n_reps=1000):
    stored = pd.read_csv(os.path.join(RES, 'simulation_raw_R1.csv.gz'))
    stored_re = stored[stored.method == 'RCT-only'].set_index(['scenario', 'rep']).est
    rows, maxdiff = [], 0.0
    for s in sim.scenarios():
        rng = np.random.default_rng(20261122 + s['scenario'])
        for r in range(n_reps):
            yR, sR, yE, sE = sim.gen(rng, s)
            if r < 5:   # regeneration check against the confirmatory RE RCT-only estimate
                m_re, *_ = kb.rct_only(yR, sR, tau=sim.TAU, logtau=sim.LOGTAU)
                maxdiff = max(maxdiff, abs(m_re.moments()[0] - stored_re.loc[(s['scenario'], r)]))
            m, *_ = kb.rct_only(yR, sR, tau=CE_TAU, logtau=CE_LOGTAU)
            mu, _ = m.moments(); lo, hi = m.quantile([0.025, 0.975], iters=45)
            rows.append({'scenario': s['scenario'], 'rep': r, 'method': NAME, 'est': mu, 'lo': lo, 'hi': hi,
                         'p_benefit': float(m.cdf(0.0)[0]), 'strength': np.nan, 'borrowed': np.nan})
    print(f'max |regenerated - stored| RE RCT-only estimate: {maxdiff:.3e}')
    assert maxdiff < 1e-9, 'data sets were not regenerated exactly'
    ce = pd.DataFrame(rows)
    ce.to_csv(os.path.join(RES, 'simulation_posthoc_ce_raw_R1.csv.gz'), index=False, compression='gzip')
    scdf = pd.read_csv(os.path.join(RES, 'simulation_scenarios_R1.csv'))
    perf_ce = sim.performance(ce, scdf)
    perf_all = pd.concat([pd.read_csv(os.path.join(RES, 'simulation_performance_R1.csv')), perf_ce], ignore_index=True)
    perf_all.to_csv(os.path.join(RES, 'simulation_performance_posthoc_ce_R1.csv'), index=False)

    # verdicts with each reference comparator (same fixed rules as the protocol)
    p = perf_all.copy()
    key = ['set', 'sub', 'delta', 'obs_bias', 'pi_O', 'n_arm', 'rct_U', 'method']
    p['sub'] = p['sub'].fillna('main')
    null = p[p.target.abs() < 1e-12][key + ['rejection', 'n_reps']].rename(columns={'rejection': 't1e', 'n_reps': 'n0'})
    p = p.merge(null, on=key, how='left')
    out = []
    for ref in ['RCT-only', NAME]:
        r = p[p.method == ref][['scenario', 'rmse', 'rmse_mcse']].rename(columns={'rmse': 'rmse_ref', 'rmse_mcse': 'rmse_ref_mcse'})
        q = p[~p.method.isin(['RCT-only', NAME, 'Obs-only'])].merge(r, on='scenario')
        d = q.rmse - q.rmse_ref; m2 = 2 * np.sqrt(q.rmse_mcse ** 2 + q.rmse_ref_mcse ** 2)
        t1_bad = q.t1e.notna() & (q.t1e > 0.05 + 2 * np.sqrt(0.05 * 0.95 / q.n0))
        harm = (d > m2) | t1_bad | (q.coverage < 0.90)
        helps = (d < -m2) & ~t1_bad & (q.coverage >= 0.90)
        q['verdict'] = np.where(harm, 'harms', np.where(helps, 'helps', 'no clear difference'))
        q['reference'] = ref
        out.append(q)
    v = pd.concat(out)
    cnt = v.groupby(['reference', 'set', 'method', 'verdict']).size().unstack(fill_value=0).reset_index()
    summ = (p[p.method.isin(['RCT-only', NAME])].assign(is_null=lambda x: x.target.abs() < 1e-12)
            .groupby(['set', 'method']).apply(lambda g: pd.Series({
                'max_type1': g[g.is_null].rejection.max(), 'mean_power_nonnull': g[~g.is_null].rejection.mean(),
                'min_coverage': g.coverage.min(), 'median_coverage': g.coverage.median(),
                'mean_width': g.width.mean(), 'max_abs_bias': g.bias.abs().max()})).reset_index())
    for name, df in [('TableS_posthoc_ce_verdicts', cnt), ('TableS_posthoc_ce_comparators', summ)]:
        df.to_csv(os.path.join(TAB, name + '.csv'), index=False)
        open(os.path.join(TAB, name + '.md'), 'w').write(df.to_markdown(index=False, floatfmt='.3f'))
        print('==', name); print(df.to_string(index=False))


if __name__ == '__main__':
    main()
