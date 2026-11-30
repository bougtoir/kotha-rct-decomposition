#!/usr/bin/env python3
"""Illustrative prospective trial-design calculation (NOT prospective validation).

Inputs come from the corrected statin data (results/statins_event_rates_R1.csv): approximate
mortality rates per 100 person-years in the RCT populations and in the observational cohorts with
reported deaths and follow-up. Three baseline-risk scenarios over a 3-year horizon; required events
(Schoenfeld) and sample size for a prespecified clinically relevant HR; precision at the size of the
existing RCT evidence; and the precision available for an underserved subgroup.
"""
import os, json
import numpy as np, pandas as pd
from scipy import stats
R1 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(R1, 'results')
er = pd.read_csv(os.path.join(RES, 'statins_event_rates_R1.csv'))
emp = json.load(open(os.path.join(RES, 'empirical_results_R1.json')))['statins']
z = stats.norm.ppf(0.975) + stats.norm.ppf(0.80)
H = 3.0
lam = {'S1 lower-risk (RCT-type, pooled RCT rate)': emp['approx_rate_RCT'] / 100,
       'S2 community HF cohort (Go 2006 rate)': float(er.loc[er.source_id == 'Go 2006', 'approx_rate_per_100py'].iloc[0]) / 100,
       'S3 advanced HF (Mozaffarian 2004 rate)': float(er.loc[er.source_id == 'Mozaffarian 2004', 'approx_rate_per_100py'].iloc[0]) / 100}
N_existing = int(pd.read_csv(os.path.join(R1, 'data', 'statins_rct_R1.csv')).n_total.sum())
rows = []
for lab, l in lam.items():
    pc = 1 - np.exp(-l * H)
    for hr in (0.85, 0.90):
        D = 4 * z ** 2 / np.log(hr) ** 2
        pt = 1 - np.exp(-l * hr * H)
        pbar = (pc + pt) / 2
        N = D / pbar
        D_exist = N_existing * pbar
        se_exist = 2 / np.sqrt(D_exist)
        pw = stats.norm.cdf(abs(np.log(hr)) / se_exist - stats.norm.ppf(0.975))
        rows.append({'scenario': lab, 'rate_per_100py': 100 * l, 'control_risk_3y': pc, 'HR': hr,
                     'abs_risk_reduction_3y_if_HR_constant': pc - pt, 'NNT_3y': 1 / (pc - pt),
                     'required_events': D, 'required_N': N, 'events_at_existing_RCT_N': D_exist, 'se_logHR_at_existing_RCT_N': se_exist,
                     'power_at_existing_RCT_N': pw})
tab = pd.DataFrame(rows)
# underserved subgroup: precision if the subgroup is 10%, 25% of a 9585-patient trial vs a dedicated trial
sub = []
l = lam['S3 advanced HF (Mozaffarian 2004 rate)']; pc = 1 - np.exp(-l * H); pt = 1 - np.exp(-l * 0.85 * H)
for share in (0.10, 0.25, 1.0):
    n = N_existing * share; D = n * (pc + pt) / 2
    sub.append({'subgroup_share': share, 'subgroup_N': n, 'subgroup_events': D, 'se_logHR': 2 / np.sqrt(D),
                'CI_halfwidth_ratio_scale': np.exp(1.96 * 2 / np.sqrt(D)),
                'power_HR0.85': stats.norm.cdf(abs(np.log(0.85)) / (2 / np.sqrt(D)) - 1.96)})
tab.to_csv(os.path.join(RES, 'design_illustration_R1.csv'), index=False)
pd.DataFrame(sub).to_csv(os.path.join(RES, 'design_subgroup_precision_R1.csv'), index=False)
print(tab.round(3).to_string(index=False)); print(pd.DataFrame(sub).round(3).to_string(index=False))
