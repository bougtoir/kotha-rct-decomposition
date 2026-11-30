#!/usr/bin/env python3
"""Numerical ledger: every number quoted in the R1 manuscript, response and cover letter is read here from
results/ and tables/ (never typed by hand). Writes results/numerical_ledger_R1.json with
{key: {"value": raw, "text": formatted, "source": file}}; manuscript templates use {{key}} placeholders."""
import json, os, hashlib
import numpy as np, pandas as pd
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
J = lambda *p: os.path.join(B, *p)
L = {}


def put(k, v, src, fmt='{:.2f}'):
    v = float(v) if isinstance(v, (np.floating, np.integer)) else v
    L[k] = {'value': v, 'text': fmt.format(v) if isinstance(v, (int, float)) else str(v), 'source': src}


def pct(k, v, src, d=1):
    put(k, 100 * v, src, '{:.%df}' % d)


emp = json.load(open(J('results', 'empirical_results_R1.json'))); S, M = emp['statins'], emp['magnesium']
src = 'results/empirical_results_R1.json'
put('st_deaths', S['rct_deaths'], src, '{:,.0f}')
put('st_legacy_ratio', S['legacy_crude_ratio_submitted'], src)
put('st_rate_ratio', S['approx_rate_ratio_RCT_over_OBS'], src)
put('st_rate_rct', S['approx_rate_RCT'], src, '{:.1f}'); put('st_rate_obs', S['approx_rate_OBS_available'], src, '{:.1f}')
for k in ('est', 'lo', 'hi'):
    put(f'st_fe_{k}', S['rct_FE'][k], src)
put('st_fe_p', S['rct_FE']['p'], src)
put('st_ois85', S['OIS_events_0.85'], src, '{:,.0f}'); put('st_if85', S['info_fraction_events_0.85'], src)
put('st_ois90', S['OIS_events_0.9'], src, '{:,.0f}'); put('st_if90', S['info_fraction_events_0.9'], src)
for k in ('est', 'lo', 'hi'):
    put(f'st_obs_{k}', S['obs_DL'][k], src)
put('st_obs_I2', S['obs_DL']['I2'], src, '{:.0f}'); put('st_obs_k', S['obs_DL']['k'], src, '{:.0f}')
put('st_compat_p', S['compatibility']['p'], src); put('st_compat_ce_p', S['compatibility_commoneffect']['p'], src)
put('st_compat_mean_ce_p', S['compatibility_meanbased_CE']['p'], src, '{:.3f}')
put('st_tip975', S['tipping_alpha_975'], src); put('st_tip95', S['tipping_alpha_95'], src)
put('st_kotha_rule', S['kotha_decision'], src)
put('mg_events', M['events'], src, '{:,.0f}')
put('mg_D2', M['D2'], src); put('mg_ois_d2_85', M['OIS_events_D2adj_0.85'], src, '{:,.0f}')
put('mg_if_d2_85', M['info_fraction_D2adj_0.85'], src)
put('mg_if_large85', M['info_fraction_fisher_large_trials_0.85'], src)
put('mg_compat_p', M['compatibility']['p'], src); put('mg_compat_mean_re_p', M['compatibility_meanbased_RE']['p'], src, '{:.3f}')
put('mg_tip975', M['tipping_alpha_975'], src); put('mg_kotha_rule', M['kotha_decision'], src)

mm = pd.read_csv(J('results', 'magnesium_meta_R1.csv')).set_index('set'); src = 'results/magnesium_meta_R1.csv'
for tag, row in [('all', 'Li2007 all 22 (primary)'), ('nomagic', 'Li2007 without MAGIC'), ('small', 'Small trials only (<5000)'),
                 ('large', 'Large trials only (ISIS-4, MAGIC)')]:
    r = mm.loc[row]
    put(f'mg_{tag}_k', r.k, src, '{:.0f}'); put(f'mg_{tag}_events', r.events, src, '{:,.0f}')
    for c in ('FE_OR', 'FE_lo', 'FE_hi', 'DL_OR', 'DL_lo', 'DL_hi', 'Bayes_OR', 'Bayes_lo', 'Bayes_hi'):
        put(f'mg_{tag}_{c}', r[c], src)
    put(f'mg_{tag}_I2', r.I2, src, '{:.0f}')
li = pd.read_csv(J('data', 'magnesium_li2007_R1.csv'))
mg = li[li.study.str.upper().str.startswith('MAGIC')].iloc[0]; src = 'data/magnesium_li2007_R1.csv'
put('magic_n', mg.n_treat + mg.n_ctrl, src, '{:,.0f}'); put('magic_e1', mg.e_treat, src, '{:.0f}'); put('magic_n1', mg.n_treat, src, '{:,.0f}')
put('magic_e0', mg.e_ctrl, src, '{:.0f}'); put('magic_n0', mg.n_ctrl, src, '{:,.0f}')
pct('magic_cr', mg.e_ctrl / mg.n_ctrl, src)

for case, f in [('st', 'statins_borrowing_methods_R1.csv'), ('mg', 'magnesium_borrowing_methods_R1.csv')]:
    d = pd.read_csv(J('results', f)); src = 'results/' + f
    for _, r in d.iterrows():
        mdl = 're' if r.rct_model.startswith('random') else 'ce'
        meth = (r.method.replace('RCT-only (Bayesian RE)', 'rct').replace('Fixed-alpha power prior (alpha=', 'fpp').replace('Normalised power prior (alpha~U(0,1))', 'npp')
                .replace('Robust MAP (w_vague=', 'rmap').replace(')', '').replace('.', ''))
        k = f'{case}_{mdl}_{meth}'
        put(k + '_hr', r.ratio_median, src); put(k + '_lo', r.ratio_lo, src); put(k + '_hi', r.ratio_hi, src)
        put(k + '_p1', r.P_lt_1, src); put(k + '_p85', r['P_lt_0.85'], src, '{:.3f}'); put(k + '_w', r.borrowing_strength, src)
so = pd.read_csv(J('results', 'statins_obs_set_sensitivity_R1.csv')); src = 'results/statins_obs_set_sensitivity_R1.csv'
put('st_horwich_rmap_hr', so.rMAP_HR.iloc[1], src); put('st_horwich_rmap_p1', so.rMAP_P_lt_1.iloc[1], src)

sa = json.load(open(J('results', 'scale_audit_R1.json')))['pooled_common_effect']; src = 'results/scale_audit_R1.json'
for nm, k in [('log_HR (published)', 'hr'), ('log_RR (crude counts)', 'rr'), ('log_OR (crude counts)', 'or')]:
    for q in ('ratio', 'lo', 'hi'):
        put(f'scale_{k}_{q}', sa[nm][q], src)
    put(f'scale_{k}_p', sa[nm]['p_two_sided'], src)

# simulation (confirmatory)
oc = pd.read_csv(J('tables', 'TableR1_3_simulation_operating_characteristics.csv')); src = 'tables/TableR1_3_simulation_operating_characteristics.csv'
put('sim_n_scen', oc.scenario.nunique(), src, '{:.0f}'); put('sim_n_main', oc[oc.set == 'main'].scenario.nunique(), src, '{:.0f}')
put('sim_n_und', oc[oc.set == 'underserved'].scenario.nunique(), src, '{:.0f}'); put('sim_n_methods', oc.method.nunique(), src, '{:.0f}')
put('sim_reps', oc.n_reps.min(), src, '{:,.0f}'); put('sim_reps_max', oc.n_reps.max(), src, '{:,.0f}')
put('sim_records', int(oc.n_reps.sum()), src, '{:,.0f}')
put('sim_main_invalid', oc[(oc.set == 'main') & ~oc.valid.astype(bool)].scenario.nunique(), src, '{:.0f}')
put('sim_main_valid', oc[(oc.set == 'main') & oc.valid.astype(bool)].scenario.nunique(), src, '{:.0f}')
SH = {'RCT-only': 'rct', 'Fixed PP a=0.3': 'fpp', 'Always-borrow a=1': 'ab', 'NPP a~U(0,1)': 'npp', 'Robust MAP w=0.5': 'rmap',
      'KOTHA (predictive conflict)': 'kp', 'KOTHA (mean-based conflict)': 'km', 'Obs-only': 'obs', 'RCT-only common-effect (post hoc)': 'ce'}
cnt = pd.read_csv(J('tables', 'TableR1_3a_verdict_counts.csv')); src = 'tables/TableR1_3a_verdict_counts.csv'
for _, r in cnt.iterrows():
    for v in ('harms', 'helps', 'no clear difference'):
        put(f"v_{r['set']}_{SH[r.method]}_{v.split()[0]}", r[v], src, '{:.0f}')
sm = pd.read_csv(J('tables', 'TableR1_3c_summary_by_method.csv')); src = 'tables/TableR1_3c_summary_by_method.csv'
for _, r in sm.iterrows():
    for c in ('max_type1', 'median_type1', 'mean_power_valid', 'min_coverage', 'max_abs_bias'):
        put(f"s_{r['set']}_{SH[r.method]}_{c}", r[c], src, '{:.3f}')
kd = pd.read_csv(J('tables', 'TableR1_3d_kotha_decisions.csv')); src = 'tables/TableR1_3d_kotha_decisions.csv'
for _, r in kd.iterrows():
    put(f"k_{r['set']}_{SH[r.method]}_{'valid' if r.valid else 'invalid'}_pborrow", r.p_borrow, src, '{:.3f}')
    put(f"k_{r['set']}_{SH[r.method]}_{'valid' if r.valid else 'invalid'}_acc", r.decision_accuracy, src, '{:.3f}')
# underserved U-c (mismatch + HTE): bias of every method
uc = oc[(oc['sub'] == 'U-c mismatch+HTE')]
src = 'tables/TableR1_3_simulation_operating_characteristics.csv'
for m, g in uc.groupby('method'):
    put(f'uc_{SH[m]}_bias_min', g.bias.min(), src, '{:.2f}'); put(f'uc_{SH[m]}_bias_max', g.bias.max(), src, '{:.2f}')
    put(f'uc_{SH[m]}_cov_min', g.coverage.min(), src, '{:.3f}')
uc_b = uc[uc.obs_bias != 0]
put('uc_bad_best_absbias', uc_b.groupby('scenario').bias.apply(lambda x: x.abs().min()).min(), src, '{:.2f}')
# worst-case robust MAP main set
rm = oc[(oc.set == 'main') & (oc.method == 'Robust MAP w=0.5')]
put('rmap_main_worst_t1_bias', rm[rm.target.abs() < 1e-12].sort_values('rejection').iloc[-1].obs_bias, src, '{:.2f}')

# post hoc common-effect comparator
pc = pd.read_csv(J('results', 'simulation_performance_posthoc_ce_R1.csv')); src = 'results/simulation_performance_posthoc_ce_R1.csv'
ce = pc[pc.method == 'RCT-only common-effect (post hoc)']; re_ = pc[pc.method == 'RCT-only']
for st in ('main', 'underserved'):
    for nm, g in (('ce', ce[ce.set == st]), ('re', re_[re_.set == st])):
        null = g[g.target.abs() < 1e-12]; nn = g[(g.target.abs() > 1e-12)]; nv = nn[nn.valid.astype(bool)]
        put(f'pc_{st}_{nm}_maxt1', null.rejection.max(), src, '{:.3f}')
        put(f'pc_{st}_{nm}_t1_mcse', null.sort_values('rejection').iloc[-1].rejection_mcse, src, '{:.3f}')
        put(f'pc_{st}_{nm}_pow_valid', nv.rejection.mean() if len(nv) else np.nan, src, '{:.3f}')
        put(f'pc_{st}_{nm}_mincov', g.coverage.min(), src, '{:.3f}'); put(f'pc_{st}_{nm}_medcov', g.coverage.median(), src, '{:.3f}')
        put(f'pc_{st}_{nm}_width', g.width.mean(), src, '{:.2f}'); put(f'pc_{st}_{nm}_rmse_med', g.rmse.median(), src, '{:.3f}')
        put(f'pc_{st}_{nm}_maxabsbias', g.bias.abs().max(), src, '{:.2f}'); put(f'pc_{st}_{nm}_empse_med', g.empSE.median(), src, '{:.3f}')
        put(f'pc_{st}_{nm}_max_mcse_cov', g.coverage_mcse.max(), src, '{:.3f}')
cev = ce[ce.set == 'main']
put('pc_main_ce_cov_lt90', int((cev.coverage < 0.90).sum()), src, '{:.0f}')
put('pc_main_ce_cov_lt90_delta0', int(((cev.coverage < 0.90) & (cev.delta == 0)).sum()), src, '{:.0f}')
ver = pd.read_csv(J('tables', 'TableS_posthoc_ce_verdicts.csv')); src = 'tables/TableS_posthoc_ce_verdicts.csv'
for _, r in ver[ver.reference != 'RCT-only'].iterrows():
    for v in ('harms', 'helps', 'no clear difference'):
        put(f"vce_{r['set']}_{SH[r.method]}_{v.split()[0]}", r[v], src, '{:.0f}')

# design illustration
di = pd.read_csv(J('results', 'design_illustration_R1.csv')); src = 'results/design_illustration_R1.csv'
for i, r in di.iterrows():
    tag = f"d{r.scenario.split()[0].lower()}_{int(round(r.HR * 100))}"
    put(tag + '_N', r.required_N, src, '{:,.0f}'); put(tag + '_ev', r.required_events, src, '{:,.0f}')
    put(tag + '_pow', r.power_at_existing_RCT_N, src, '{:.2f}'); put(tag + '_risk', 100 * r.control_risk_3y, src, '{:.0f}')
sg = pd.read_csv(J('results', 'design_subgroup_precision_R1.csv')); src = 'results/design_subgroup_precision_R1.csv'
for _, r in sg.iterrows():
    put(f"sg{int(round(r.subgroup_share * 100))}_pow", r['power_HR0.85'], src, '{:.2f}')
    put(f"sg{int(round(r.subgroup_share * 100))}_N", r.subgroup_N, src, '{:,.0f}')

# source verification status counts
lg = pd.read_csv(J('data', 'SOURCE_VERIFICATION_LEDGER_R1B.csv')); src = 'data/SOURCE_VERIFICATION_LEDGER_R1B.csv'
put('ledger_rows', len(lg), src, '{:.0f}')
put('ledger_secondary', int(lg.status.str.startswith('SECONDARY').sum()), src, '{:.0f}')
put('ledger_pubmed', int(lg.status.str.startswith('VERIFIED').sum()), src, '{:.0f}')

# Gate 3: Stage C targeted validation (docs/gate3/stage_c_protocol_R1.md)
SC = json.load(open(J('results', 'stagec_summary_R1.json'))); src = 'results/stagec_summary_R1.json'
put('sc_n_scen', SC['n_scenarios'], src, '{:.0f}'); put('sc_reps', SC['n_reps'], src, '{:,.0f}')
SCS = {'Fixed PP a=0.3': 'fpp', 'Robust MAP w=0.5': 'rmap', 'KOTHA without Stage C': 'k0', 'KOTHA with Stage C': 'kc',
       'KOTHA with Stage C (NCO only)': 'kn', 'Robust MAP + Stage C': 'rc'}
for m, s in SCS.items():
    r = SC[m]
    put(f'sc_{s}_harm', r['harmful_borrow_freq'], src, '{:.3f}'); put(f'sc_{s}_ben', r['beneficial_borrow_freq'], src, '{:.3f}')
    put(f'sc_{s}_ben1', r['beneficial_borrow_freq_rho1'], src, '{:.3f}'); put(f'sc_{s}_t1', r['max_t1e'], src, '{:.3f}')
    put(f'sc_{s}_mincov', r['min_coverage'], src, '{:.3f}'); put(f'sc_{s}_rmser', r['valid_uninf_mean_rmse_ratio_vs_rmap'], src, '{:.2f}')
    put(f'sc_{s}_rmse', r['valid_uninf_mean_rmse'], src, '{:.3f}')
put('sc_rct_rmse', SC['KOTHA with Stage C']['valid_uninf_mean_rmse_rct'], src, '{:.3f}')
vb = pd.read_csv(J('tables', 'TableG3_stagec_verdicts_by_validity.csv')); src = 'tables/TableG3_stagec_verdicts_by_validity.csv'
for _, r in vb.iterrows():
    if r.method in SCS:
        for v in ('harms', 'helps', 'no clear difference'):
            put(f"scv_{SCS[r.method]}_{'valid' if r.valid else 'invalid'}_{v.split()[0]}", r[v], src, '{:.0f}')
bc = pd.read_csv(J('tables', 'TableG3_stagec_borrow_by_cfg_bias.csv')); src = 'tables/TableG3_stagec_borrow_by_cfg_bias.csv'
for _, r in bc.iterrows():
    if r.method in SCS:
        for b, lab in [('0.0', '0'), ('-0.1', '10'), ('-0.25', '25')]:
            put(f"scb_{SCS[r.method]}_{r.cfg}_{lab}", r[b], src, '{:.3f}')
# Gate 3: two-world nonidentification example
TW = json.load(open(J('results', 'two_worlds_R1.json'))); src = 'results/two_worlds_R1.json'
put('tw_reps', TW['reps'], src, '{:,.0f}'); put('tw_gap', TW['target_A'] - TW['target_B'], src, '{:.2f}')
put('tw_se_reldiff', 100 * TW['confirmatory_generator_obs_se_max_rel_diff'], src, '{:.1f}')
for m, s in [('RCT-only', 'rct'), ('Robust MAP w=0.5', 'rmap'), ('Fixed PP a=0.3', 'fpp'), ('KOTHA with Stage C', 'kc')]:
    r = TW['methods'][m]
    put(f'tw_{s}_bA', r['bias_A'], src, '{:+.3f}'); put(f'tw_{s}_bB', r['bias_B'], src, '{:+.3f}'); put(f'tw_{s}_sum', r['sum_abs_bias'], src, '{:.3f}')
# Gate 3: worked prospective design example (illustrative)
DP = json.load(open(J('results', 'design_prospective_R1.json'))); src = 'results/design_prospective_R1.json'
put('dp_lamR', DP['lam_R_per_100py'], src, '{:.1f}'); put('dp_lamU', DP['lam_U_per_100py'], src, '{:.1f}')
put('dp_Dreq', DP['D_req_U'], src, '{:,.0f}'); put('dp_NUreq', DP['N_U_req'], src, '{:,.0f}'); put('dp_Ntot', DP['N_total'], src, '{:,.0f}')
put('dp_VE', DP['V_E'], src, '{:.4f}'); put('dp_ext1', DP['ext_event_equiv_alpha1_nobias'], src, '{:,.0f}')
put('dp_ext_b10', DP['ext_event_cap_bmax010'], src, '{:,.0f}'); put('dp_ext_b05', DP['ext_event_cap_bmax005'], src, '{:,.0f}')
ds = pd.read_csv(J('tables', 'TableG3_design_stratum_precision.csv')); src = 'tables/TableG3_design_stratum_precision.csv'
for _, r in ds[ds.HR_R == 0.97].iterrows():
    tag = f"dp{int(round(100 * r.U_share))}"
    put(tag + '_NU', r.N_U, src, '{:,.0f}'); put(tag + '_evU', r.events_U, src, '{:,.0f}'); put(tag + '_powU', r.power_U, src, '{:.2f}')
    if r.U_share < 1:
        put(tag + '_mdd', r.mdd_interaction_logHR, src, '{:.2f}'); put(tag + '_powint', r.power_interaction, src, '{:.2f}')
dbc = pd.read_csv(J('tables', 'TableG3_design_borrowing_cap.csv')); src = 'tables/TableG3_design_borrowing_cap.csv'
for _, r in dbc.iterrows():
    tag = f"dpb{int(round(100 * r.b_max))}_a{int(round(100 * r.alpha))}"
    put(tag + '_need', r.randomized_U_N_needed, src, '{:,.0f}')

mz = pd.read_csv(J('results', 'gate3f_mozaffarian_sensitivity_R1.csv')); src = 'results/gate3f_mozaffarian_sensitivity_R1.csv'
for i, tag in enumerate(['mz_prim', 'mz_m2', 'mz_ps', 'mz_m1', 'mz_rm']):
    r = mz.iloc[i]
    if tag != 'mz_rm':
        put(tag + '_in', r.moz_hr, src); put(tag + '_inlo', r.moz_lo, src); put(tag + '_inhi', r.moz_hi, src)
    put(tag + '_hr', r.rMAP_HR, src); put(tag + '_p1', r.rMAP_P_lt_1, src)
alt = mz.iloc[1:]
put('mz_alt_min', alt.rMAP_HR.min(), src); put('mz_alt_max', alt.rMAP_HR.max(), src)
put('mz_alt_tip', 'reached' if alt.tipping_alpha_975.notna().any() else 'not reached', src, '{}')

cr = pd.read_csv(J('data', 'statins_rct_R1.csv')).set_index('source_id').loc['CORONA 2007']; src = 'data/statins_rct_R1.csv'
put('cor_n', cr.n_total, src, '{:,.0f}'); put('cor_d1', cr.deaths_trt, src, '{:.0f}'); put('cor_d0', cr.deaths_ctl, src, '{:.0f}')
put('cor_hr', cr.hr, src); put('cor_lo', cr.hr_lo, src); put('cor_hi', cr.hr_hi, src)
import scale_audit_R1 as SA; src = 'code/scale_audit_R1.py (ARMS)'
put('cor_n1', SA.ARMS['CORONA 2007']['n1'], src, '{:,.0f}'); put('cor_n0', SA.ARMS['CORONA 2007']['n0'], src, '{:,.0f}')

out = J('results', 'numerical_ledger_R1.json')
json.dump(L, open(out, 'w'), indent=1, default=float)
print(len(L), 'entries ->', out, hashlib.sha256(open(out, 'rb').read()).hexdigest()[:16])
