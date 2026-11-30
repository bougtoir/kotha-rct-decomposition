#!/usr/bin/env python3
"""Summarise the Gate 3 Stage C validation with the prespecified rules (docs/gate3/stage_c_protocol_R1.md)."""
import os, sys, json
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import simulation_R1 as S
R1 = S.R1; RES = S.RES; T = os.path.join(R1, 'tables')
raw = pd.read_csv(os.path.join(RES, 'stagec_raw_R1.csv.gz'))
sc = pd.read_csv(os.path.join(RES, 'stagec_scenarios_R1.csv'))
raw['strength'] = np.nan
perf = S.performance(raw.drop(columns=['borrowed']).assign(borrowed=np.nan), sc)
bor = raw.groupby(['scenario', 'method']).borrowed.agg(['mean', 'count']).reset_index().rename(columns={'mean': 'p_borrow'})
bor['p_borrow_mcse'] = np.sqrt(bor.p_borrow * (1 - bor.p_borrow) / bor['count'])
p = perf.drop(columns=[c for c in ['p_borrow', 'decision_correct'] if c in perf]).merge(bor.drop(columns='count'), on=['scenario', 'method'])
key = ['cfg', 'obs_bias', 'rho', 'n_arm']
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
rm = p[p.method == 'Robust MAP w=0.5'][['scenario', 'rmse']].rename(columns={'rmse': 'rmse_rmap'})
p = p.merge(rm, on='scenario'); p['rmse_ratio_vs_rmap'] = p.rmse / p.rmse_rmap
p.to_csv(os.path.join(T, 'TableG3_stagec_operating_characteristics.csv'), index=False)

M = ['Fixed PP a=0.3', 'Robust MAP w=0.5', 'KOTHA without Stage C', 'KOTHA with Stage C', 'KOTHA with Stage C (NCO only)', 'Robust MAP + Stage C']
out = {}
q = p[p.method.isin(M)]
vc = q.groupby(['method', 'valid', 'verdict']).size().unstack(fill_value=0).reset_index()
vc.to_csv(os.path.join(T, 'TableG3_stagec_verdicts_by_validity.csv'), index=False)
br = q.groupby(['method', 'valid', 'rho']).p_borrow.mean().unstack().reset_index()
br.to_csv(os.path.join(T, 'TableG3_stagec_borrow_frequency.csv'), index=False)
br2 = q.groupby(['method', 'cfg', 'obs_bias']).p_borrow.mean().unstack().reset_index()
br2.to_csv(os.path.join(T, 'TableG3_stagec_borrow_by_cfg_bias.csv'), index=False)
summ = q.groupby('method').agg(max_t1e=('t1e', 'max'), min_coverage=('coverage', 'min'), max_abs_bias=('bias', lambda x: np.abs(x).max())).reset_index()
vu = q[q.valid & (q.n_arm == 200)].groupby('method').agg(valid_uninf_mean_rmse=('rmse', 'mean'), valid_uninf_mean_rmse_ratio_vs_rmap=('rmse_ratio_vs_rmap', 'mean'),
                                                          valid_uninf_mean_rmse_rct=('rmse_rct', 'mean')).reset_index()
hb = q[~q.valid].groupby('method').p_borrow.mean().rename('harmful_borrow_freq').reset_index()
bb = q[q.valid].groupby('method').p_borrow.mean().rename('beneficial_borrow_freq').reset_index()
bb1 = q[q.valid & (q.rho == 1.0)].groupby('method').p_borrow.mean().rename('beneficial_borrow_freq_rho1').reset_index()
summ = summ.merge(vu, on='method').merge(hb, on='method').merge(bb, on='method').merge(bb1, on='method')
summ.to_csv(os.path.join(T, 'TableG3_stagec_summary_by_method.csv'), index=False)
for f in ['TableG3_stagec_verdicts_by_validity', 'TableG3_stagec_borrow_frequency', 'TableG3_stagec_borrow_by_cfg_bias', 'TableG3_stagec_summary_by_method']:
    pd.read_csv(os.path.join(T, f + '.csv')).to_markdown(open(os.path.join(T, f + '.md'), 'w'), index=False, floatfmt='.3f')
g = lambda meth, col: float(summ.set_index('method').loc[meth, col])
out = {m_: {c: g(m_, c) for c in summ.columns if c != 'method'} for m_ in M}
out['n_scenarios'] = int(sc.shape[0]); out['n_reps'] = int(raw.rep.max() + 1)
out['max_rejection_mcse'] = float(p.rejection_mcse.max()); out['max_rmse_mcse'] = float(p.rmse_mcse.max())
json.dump(out, open(os.path.join(RES, 'stagec_summary_R1.json'), 'w'), indent=1)
print(summ.round(3).to_string()); print(vc.to_string()); print(br.round(3).to_string()); print(br2.round(3).to_string())
