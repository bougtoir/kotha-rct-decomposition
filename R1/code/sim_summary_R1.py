#!/usr/bin/env python3
"""Apply the prespecified interpretation rules (protocol: 'Interpretation rules (fixed in advance)') to
results/simulation_performance_R1.csv and write tables/TableR1_3*.{csv,md}."""
import os
import numpy as np, pandas as pd
R1 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES, T = os.path.join(R1, 'results'), os.path.join(R1, 'tables')
p = pd.read_csv(os.path.join(RES, 'simulation_performance_R1.csv'))
p['sub'] = p['sub'].fillna('main')
key = ['set', 'sub', 'delta', 'obs_bias', 'pi_O', 'n_arm', 'rct_U']
null = p[p.target.abs() < 1e-12][key + ['method', 'rejection', 'rejection_mcse']].rename(columns={'rejection': 't1e', 'rejection_mcse': 't1e_mcse'})
p = p.merge(null, on=key + ['method'], how='left')
ref = p[p.method == 'RCT-only'][['scenario', 'rmse', 'rmse_mcse']].rename(columns={'rmse': 'rmse_rct', 'rmse_mcse': 'rmse_rct_mcse'})
p = p.merge(ref, on='scenario')
d = p.rmse - p.rmse_rct; m = 2 * np.sqrt(p.rmse_mcse ** 2 + p.rmse_rct_mcse ** 2)
t1_bad = p.t1e.notna() & (p.t1e > 0.05 + 2 * np.sqrt(0.05 * 0.95 / p.n_reps))
harm = (d > m) | t1_bad | (p.coverage < 0.90)
helps = (d < -m) & (p.coverage >= 0.90) & ~t1_bad
p['verdict'] = np.where(p.method == 'RCT-only', 'reference', np.where(harm, 'harms', np.where(helps, 'helps', 'no clear difference')))
p['t1e_inflated'] = t1_bad
p.to_csv(os.path.join(T, 'TableR1_3_simulation_operating_characteristics.csv'), index=False)
meths = ['Fixed PP a=0.3', 'Always-borrow a=1', 'NPP a~U(0,1)', 'Robust MAP w=0.5', 'KOTHA (predictive conflict)', 'KOTHA (mean-based conflict)']
nonref = p[p.method.isin(meths)]
cnt = nonref.groupby(['set', 'method', 'verdict']).size().unstack(fill_value=0).reset_index()
ev = nonref.groupby(['set', 'method', 'valid', 'verdict']).size().unstack(fill_value=0).reset_index()
t1 = p[(p.target.abs() < 1e-12)].groupby(['set', 'method']).agg(max_type1=('rejection', 'max'), median_type1=('rejection', 'median')).reset_index()
pw = p[(p.target.abs() > 1e-12) & p.valid.astype(bool)].groupby(['set', 'method']).agg(mean_power_valid=('rejection', 'mean')).reset_index()
cov = p.groupby(['set', 'method']).agg(min_coverage=('coverage', 'min'), max_abs_bias=('bias', lambda x: np.max(np.abs(x)))).reset_index()
summ = t1.merge(pw, on=['set', 'method'], how='left').merge(cov, on=['set', 'method'])
k = p[p.method.str.startswith('KOTHA')].groupby(['set', 'method', 'valid']).agg(p_borrow=('p_borrow', 'mean'), decision_accuracy=('decision_correct', 'mean')).reset_index()
u = p[p.set == 'underserved'][['sub', 'theta0', 'obs_bias', 'method', 'bias', 'rmse', 'coverage', 'rejection', 'width', 'verdict']]
def md(df):
    f = lambda v: f'{v:.3f}' if isinstance(v, (float, np.floating)) else str(v)
    return '| ' + ' | '.join(df.columns) + ' |\n|' + '---|' * len(df.columns) + '\n' + '\n'.join('| ' + ' | '.join(f(v) for v in r) + ' |' for r in df.itertuples(index=False)) + '\n'
for name, df in [('TableR1_3a_verdict_counts', cnt), ('TableR1_3b_verdict_by_validity', ev), ('TableR1_3c_summary_by_method', summ), ('TableR1_3d_kotha_decisions', k), ('TableR1_3e_underserved', u)]:
    df.to_csv(os.path.join(T, name + '.csv'), index=False); open(os.path.join(T, name + '.md'), 'w').write(md(df))
    print('==', name); print(df.round(3).to_string(index=False))
