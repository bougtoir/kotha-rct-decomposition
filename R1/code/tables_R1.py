#!/usr/bin/env python3
"""Generate R1 tables (markdown + csv) and the empirical-quantity source ledger from results/ and data/.
No number in the Gate 2A reports' tables is typed by hand; they are produced here."""
import os, json
import numpy as np, pandas as pd
R1 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D, RES, T = os.path.join(R1, 'data'), os.path.join(R1, 'results'), os.path.join(R1, 'tables')
os.makedirs(T, exist_ok=True)
f3 = lambda x: '' if pd.isna(x) else (f'{x:.3f}' if isinstance(x, float) else str(x))
def md(df):
    cols = list(df.columns)
    return '\n'.join(['| ' + ' | '.join(cols) + ' |', '|' + '---|' * len(cols)] +
                     ['| ' + ' | '.join(f3(v) if isinstance(v, float) else str(v) for v in r) + ' |' for r in df.itertuples(index=False)]) + '\n'
out = {}
rct = pd.read_csv(os.path.join(D, 'statins_rct_R1.csv')); obs = pd.read_csv(os.path.join(D, 'statins_obs_R1.csv'))
st = pd.concat([rct, obs])
t1a = st[['source_id', 'role', 'population', 'outcome', 'followup', 'n_total', 'deaths_total', 'deaths_trt', 'deaths_ctl', 'hr', 'hr_lo', 'hr_hi', 'ci_level', 'estimate_type', 'pmid', 'primary_analysis']].copy()
for c in ['n_total', 'deaths_total', 'deaths_trt', 'deaths_ctl']:
    t1a[c] = t1a[c].map(lambda v: 'NR' if pd.isna(v) else f'{int(v):,}')
t1a['pmid'] = t1a.pmid.astype(int).astype(str)
out['TableR1_1a_statin_inputs'] = t1a
mg = pd.read_csv(os.path.join(D, 'magnesium_li2007_R1.csv'))
t1b = mg[['study', 'year', 'e_treat', 'n_treat', 'e_ctrl', 'n_ctrl', 'large_trial', 'publication_note']].fillna('')
out['TableR1_1b_magnesium_inputs'] = t1b
for case in ['statins', 'magnesium']:
    b = pd.read_csv(os.path.join(RES, f'{case}_borrowing_methods_R1.csv'))
    b['ratio (95% CrI)'] = b.apply(lambda r: f'{r.ratio_median:.2f} ({r.ratio_lo:.2f}-{r.ratio_hi:.2f})', axis=1)
    out[f'TableR1_2_{case}_borrowing'] = b[['rct_model', 'method', 'family', 'ratio (95% CrI)', 'P_lt_1', 'P_lt_0.85', 'borrowing_strength']]
mm = pd.read_csv(os.path.join(RES, 'magnesium_meta_R1.csv'))
mm['FE OR (95% CI)'] = mm.apply(lambda r: f'{r.FE_OR:.2f} ({r.FE_lo:.2f}-{r.FE_hi:.2f})', axis=1)
mm['DL OR (95% CI)'] = mm.apply(lambda r: f'{r.DL_OR:.2f} ({r.DL_lo:.2f}-{r.DL_hi:.2f})', axis=1)
mm['Bayes RE OR (95% CrI)'] = mm.apply(lambda r: f'{r.Bayes_OR:.2f} ({r.Bayes_lo:.2f}-{r.Bayes_hi:.2f})', axis=1)
out['TableR1_2c_magnesium_sets'] = mm[['set', 'k', 'events', 'FE OR (95% CI)', 'FE_p', 'DL OR (95% CI)', 'DL_p', 'I2', 'Bayes RE OR (95% CrI)']]
dz = pd.read_csv(os.path.join(RES, 'design_illustration_R1.csv'))
out['TableR1_4_design_illustration'] = dz[['scenario', 'rate_per_100py', 'control_risk_3y', 'HR', 'abs_risk_reduction_3y_if_HR_constant', 'NNT_3y', 'required_events', 'required_N', 'power_at_existing_RCT_N']]
out['TableR1_4b_subgroup_precision'] = pd.read_csv(os.path.join(RES, 'design_subgroup_precision_R1.csv'))
pp = os.path.join(RES, 'simulation_performance_R1.csv')
if os.path.exists(pp):
    p = pd.read_csv(pp)
    keep = ['set', 'scenario', 'theta0', 'delta', 'obs_bias', 'pi_O', 'n_arm', 'rct_U', 'method', 'bias', 'bias_mcse', 'empSE', 'rmse', 'rmse_mcse', 'coverage', 'coverage_mcse', 'width', 'rejection', 'rejection_mcse', 'mean_strength', 'p_borrow', 'decision_correct', 'valid']
    if 'sub' in p.columns: keep.insert(1, 'sub')
    out['TableR1_3_simulation_operating_characteristics'] = p[[c for c in keep if c in p.columns]]
for k, df in out.items():
    df.to_csv(os.path.join(T, k + '.csv'), index=False)
    if k != 'TableR1_3_simulation_operating_characteristics':
        open(os.path.join(T, k + '.md'), 'w').write(md(df))
# empirical-quantity source ledger
emp = json.load(open(os.path.join(RES, 'empirical_results_R1.json')))
L = []
for _, r in st.iterrows():
    for fld in ['n_total', 'deaths_total', 'deaths_trt', 'deaths_ctl', 'hr', 'hr_lo', 'hr_hi']:
        if pd.notna(r[fld]):
            L.append(dict(quantity=f'{r.source_id}.{fld}', value=r[fld], source=f'PMID {int(r.pmid)} (PubMed abstract; raw/pubmed/{r.raw_file})', location='abstract',
                          numerator_or_estimate=r[fld], denominator=r.n_total if fld.startswith('deaths') else '', outcome=r.outcome, population=r.population,
                          followup=r.followup, transformation='log(HR); SE=(log hi-log lo)/(2 z_{(1+level)/2})' if fld.startswith('hr') else 'none',
                          destination='statins: RCT-only / external summary / borrowing / event rates' if r.primary_analysis == 'yes' else 'sensitivity only (composite outcome)'))
for _, r in mg.iterrows():
    L.append(dict(quantity=f'Mg {r.study} {r.year} counts', value=f'{r.e_treat}/{r.n_treat} vs {r.e_ctrl}/{r.n_ctrl}', source='metadat 1.6-0 dat.li2007 (Li et al. 2007, Cochrane CD002755); raw/cran/metadat_1.6-0.tar.gz',
                  location='dataset row', numerator_or_estimate=f'{r.e_treat}; {r.e_ctrl}', denominator=f'{r.n_treat}; {r.n_ctrl}', outcome='all-cause mortality (short-term, as in review)',
                  population='suspected/confirmed AMI', followup='in-hospital / up to 30 days as reported in review', transformation='log-OR, Woolf SE (0.5 cc if zero cell)',
                  destination='magnesium: all-22 primary; large-trial RCT likelihood if ISIS-4/MAGIC else external small-trial prior'))
L.append(dict(quantity='MAGIC (primary report) 475/3113 vs 472/3100', value='OR 1.0 (0.9-1.2)', source='PMID 12401244 (Lancet 2002); raw/pubmed/pmid_12401244.txt', location='abstract',
              numerator_or_estimate='475; 472', denominator='3113; 3100', outcome='30-day all-cause mortality', population='STEMI, age>=65 eligible for reperfusion or any age ineligible',
              followup='30 days', transformation='cross-check of dat.li2007 counts', destination='verification only'))
pd.DataFrame(L).to_csv(os.path.join(R1, 'data', 'SOURCE_VERIFICATION_LEDGER_R1.csv'), index=False)
print('tables:', sorted(os.listdir(T))); print('ledger rows', len(L))
