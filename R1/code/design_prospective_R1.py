#!/usr/bin/env python3
"""Gate 3 worked prospective design example (ILLUSTRATIVE, not validated).

Future trial whose target estimand includes a stratum U with higher baseline risk (advanced heart failure,
mortality rate from Mozaffarian 2004 in the corrected statin data) besides the RCT-type population (pooled
RCT rate). Shows how enrolment share, event rates and effect modification determine stratum-specific
precision, and how much randomized information discounted external evidence could at most replace
under an explicit bias allowance. Formulas (1:1 allocation, log hazard ratio, Schoenfeld):
  D_req = 4 (z_{1-a/2} + z_{1-b})^2 / theta^2;  SE(theta_U) = 2/sqrt(D_U);  SE(Delta) = sqrt(4/D_U + 4/D_R)
  external information with bias allowance b_max and discount a: I_ext = a / (V_E + b_max^2),
  event-equivalent 4 I_ext, so randomized U events needed = max(0, D_req - 4 I_ext).
"""
import os, json
import numpy as np, pandas as pd
from scipy import stats
R1 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES, TAB = os.path.join(R1, 'results'), os.path.join(R1, 'tables')
er = pd.read_csv(os.path.join(RES, 'statins_event_rates_R1.csv'))
emp = json.load(open(os.path.join(RES, 'empirical_results_R1.json')))['statins']
za, zb = stats.norm.ppf(0.975), stats.norm.ppf(0.80); z = za + zb
H, N_TOTAL, HR_U = 3.0, int(pd.read_csv(os.path.join(R1, 'data', 'statins_rct_R1.csv')).n_total.sum()), 0.85
lam_R = emp['approx_rate_RCT'] / 100
lam_U = float(er.loc[er.source_id == 'Mozaffarian 2004', 'approx_rate_per_100py'].iloc[0]) / 100
V_E = emp['external_summary']['V_E']


def pbar(lam, hr):
    return ((1 - np.exp(-lam * H)) + (1 - np.exp(-lam * hr * H))) / 2


D_req = 4 * z ** 2 / np.log(HR_U) ** 2
rows = []
for hr_R in (0.85, 0.97):
    for share in (0.10, 0.25, 0.50, 1.00):
        nU = N_TOTAL * share; nR = N_TOTAL - nU
        DU = nU * pbar(lam_U, HR_U); DR = nR * pbar(lam_R, hr_R)
        seU = 2 / np.sqrt(DU)
        se_int = np.sqrt(4 / DU + 4 / DR) if DR > 0 else np.nan
        rows.append(dict(HR_R=hr_R, HR_U=HR_U, delta_logHR=np.log(HR_U) - np.log(hr_R), U_share=share, N_U=nU, events_U=DU, events_R=DR,
                         se_logHR_U=seU, power_U=stats.norm.cdf(abs(np.log(HR_U)) / seU - za),
                         mdd_interaction_logHR=z * se_int, power_interaction=(stats.norm.cdf(abs(np.log(HR_U) - np.log(hr_R)) / se_int - za)
                                                                               if DR > 0 and hr_R != HR_U else np.nan)))
tab = pd.DataFrame(rows)
N_U_req = D_req / pbar(lam_U, HR_U)
bor = []
for bmax in (0.0, 0.05, 0.10, 0.25):
    for a in (0.0, 0.25, 0.5, 1.0):
        I = a / (V_E + bmax ** 2); ev = 4 * I
        need = max(0.0, D_req - ev)
        bor.append(dict(b_max=bmax, alpha=a, external_event_equivalent=ev, randomized_U_events_needed=need,
                        randomized_U_N_needed=need / pbar(lam_U, HR_U)))
bor = pd.DataFrame(bor)
out = dict(lam_R_per_100py=100 * lam_R, lam_U_per_100py=100 * lam_U, horizon_years=H, N_total=N_TOTAL, HR_U=HR_U,
           D_req_U=D_req, N_U_req=N_U_req, V_E=V_E, ext_event_equiv_alpha1_nobias=4 / V_E,
           ext_event_cap_bmax010=4 / (V_E + 0.01), ext_event_cap_bmax005=4 / (V_E + 0.0025))
json.dump(out, open(os.path.join(RES, 'design_prospective_R1.json'), 'w'), indent=1)
tab.to_csv(os.path.join(TAB, 'TableG3_design_stratum_precision.csv'), index=False)
bor.to_csv(os.path.join(TAB, 'TableG3_design_borrowing_cap.csv'), index=False)
print(json.dumps(out, indent=1)); print(tab.round(3).to_string()); print(bor.round(1).to_string())
