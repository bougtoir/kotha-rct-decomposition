#!/usr/bin/env python3
"""Gate 2B scale audit (statins): consistent-scale sensitivity for the RCT-only analysis.

All statin inputs (RCT and observational) are published hazard ratios, so the borrowing analysis is on a
single log-HR scale. This script checks whether the RCT-only conclusion depends on the HR scale by
re-analysing the RCT arm-level death counts on the log-RR and log-OR scales (crude, cumulative incidence;
ignores censoring/follow-up). CORONA arm sizes are not stated in the PubMed abstract; they were verified against Lorgelly et al. 2010 (CORONA investigators, PMC2796144, Results and Table 1).
Observational studies are NOT converted: no defensible HR->OR conversion exists for adjusted cohort HRs.
"""
import os, json
import numpy as np
from scipy import stats
R1 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# arm sizes: GISSI-HF verified (PubMed abstract); CORONA verified (Lorgelly et al. 2010, PMC2796144, Table 1)
ARMS = {'CORONA 2007': dict(e1=728, n1=2514, e0=759, n0=2497, status='arm sizes verified against the primary report (NEJM 2007, p.2253 and Table 1) and Lorgelly et al. 2010 (PMC2796144, Table 1)'),
        'GISSI-HF 2008': dict(e1=657, n1=2285, e0=644, n0=2289, status='verified against PubMed abstract')}


def fe(y, s):
    w = 1 / np.asarray(s) ** 2; m = np.sum(w * y) / np.sum(w); se = np.sqrt(1 / np.sum(w))
    return m, se


def summ(m, se):
    return {'ratio': float(np.exp(m)), 'lo': float(np.exp(m - 1.959964 * se)), 'hi': float(np.exp(m + 1.959964 * se)),
            'p_two_sided': float(2 * stats.norm.sf(abs(m / se)))}


def main():
    out = {'note': __doc__.strip(), 'per_trial': {}, 'pooled_common_effect': {}}
    import pandas as pd
    rct = pd.read_csv(os.path.join(R1, 'data', 'statins_rct_R1.csv'))
    z = lambda lvl: stats.norm.ppf(0.5 + lvl / 2)
    yH = np.log(rct.hr.values); sH = (np.log(rct.hr_hi) - np.log(rct.hr_lo)).values / (2 * z(rct.ci_level.values))
    yRR, sRR, yOR, sOR = [], [], [], []
    for k, a in ARMS.items():
        p1, p0 = a['e1'] / a['n1'], a['e0'] / a['n0']
        lrr = np.log(p1 / p0); srr = np.sqrt(1 / a['e1'] - 1 / a['n1'] + 1 / a['e0'] - 1 / a['n0'])
        lor = np.log(a['e1'] * (a['n0'] - a['e0']) / (a['e0'] * (a['n1'] - a['e1'])))
        sor = np.sqrt(1 / a['e1'] + 1 / (a['n1'] - a['e1']) + 1 / a['e0'] + 1 / (a['n0'] - a['e0']))
        yRR.append(lrr); sRR.append(srr); yOR.append(lor); sOR.append(sor)
        out['per_trial'][k] = {'status': a['status'], 'risk_trt': p1, 'risk_ctl': p0,
                               'RR': summ(lrr, srr), 'OR': summ(lor, sor)}
    for name, (y, s) in {'log_HR (published)': (yH, sH), 'log_RR (crude counts)': (np.array(yRR), np.array(sRR)),
                         'log_OR (crude counts)': (np.array(yOR), np.array(sOR))}.items():
        out['pooled_common_effect'][name] = summ(*fe(y, s))
    json.dump(out, open(os.path.join(R1, 'results', 'scale_audit_R1.json'), 'w'), indent=2)
    print(json.dumps(out['pooled_common_effect'], indent=2))
    for k, v in out['per_trial'].items():
        print(k, {m: round(v[m]['ratio'], 4) for m in ('RR', 'OR')}, v['status'])


if __name__ == '__main__':
    main()
