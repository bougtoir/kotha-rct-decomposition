"""Supplementary tables S1-S17 rendered from tables/ and results/ CSVs (no typed numbers)."""
import os, re, json
import pandas as pd
R1 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda *p: os.path.join(R1, *p)
NM = {'RCT-only': 'RCT-only (random effects)', 'RCT-only common-effect (post hoc)': 'RCT-only (common effect; post hoc)', 'Fixed PP a=0.3': 'Fixed power prior, α = 0.3',
      'Always-borrow a=1': 'Always borrow, α = 1', 'NPP a~U(0,1)': 'Normalized power prior', 'Robust MAP w=0.5': 'Robust MAP, w = 0.5',
      'KOTHA (predictive conflict)': 'KOTHA workflow (primary)', 'KOTHA (mean-based conflict)': 'KOTHA workflow (mean-based test)', 'Obs-only': 'Observational data only'}


def r3(d):
    return d.apply(lambda c: c.map(lambda x: f'{x:.3f}' if isinstance(x, float) else x))


def render(md, pb):
    T = []
    s1 = pd.read_csv(J('data', 'SOURCE_VERIFICATION_LEDGER_R1B.csv'))
    s1 = s1[['study', 'role', 'case', 'pmid', 'doi', 'outcome', 'numerator_deaths', 'denominator', 'followup', 'measure', 'source_location', 'status']].fillna('')
    T.append(('Table S1. Source-verification ledger. Status records whether each value was verified against a PubMed abstract, a published secondary dataset, or remains provisional; the Mozaffarian and CORONA reports were also checked against author-supplied full texts; full texts could not be accessed for the other listed primary articles (no open-access copy; publisher access refused on 2026-11-22).', s1))
    T.append(('Table S2. Magnesium: meta-analysis of alternative evidence sets.', pd.read_csv(J('tables', 'TableR1_2c_magnesium_sets.csv')).pipe(r3)))
    sc = json.load(open(J('results', 'scale_audit_R1.json'))); rows = []
    f = lambda x: f"{x['ratio']:.3f} ({x['lo']:.3f} to {x['hi']:.3f})"
    for t, v in sc['per_trial'].items():
        rows.append({'Analysis': t, 'Risk ratio (95% CI)': f(v['RR']), 'Odds ratio (95% CI)': f(v['OR']), 'Hazard ratio (published)': '', 'Note': v['status']})
    pc = sc['pooled_common_effect']
    rows.append({'Analysis': 'Pooled, common effect', 'Risk ratio (95% CI)': f(pc['log_RR (crude counts)']), 'Odds ratio (95% CI)': f(pc['log_OR (crude counts)']),
                 'Hazard ratio (published)': f(pc['log_HR (published)']), 'Note': ''})
    T.append(('Table S3. Statins: RCT-only analysis on the published log hazard ratio and on crude log risk-ratio and log odds-ratio scales computed from arm-level deaths. CORONA arm sizes (2,514 rosuvastatin, 2,497 placebo) were verified against the full text of the primary report (Table 1) and agree with the CORONA economic evaluation (Lorgelly et al., 2010, Results and Table 1). Observational adjusted hazard ratios cannot be converted to these scales, so no borrowing analysis was done on them.', pd.DataFrame(rows).fillna('')))
    T.append(('Table S4. Statins: robust MAP sensitivity analysis by observational evidence set.', pd.read_csv(J('results', 'statins_obs_set_sensitivity_R1.csv')).pipe(r3)))
    v = pd.read_csv(J('tables', 'TableR1_3a_verdict_counts.csv')); v['method'] = v.method.map(NM)
    T.append(('Table S5. Prespecified verdicts against random-effects RCT-only, by scenario set (number of scenarios).', v))
    v = pd.read_csv(J('tables', 'TableR1_3b_verdict_by_validity.csv')); v['method'] = v.method.map(NM)
    T.append(('Table S6. Prespecified verdicts by whether borrowing was valid.', v))
    v = pd.read_csv(J('tables', 'TableR1_3d_kotha_decisions.csv')); v['method'] = v.method.map(NM)
    T.append(('Table S7. Decision performance of the KOTHA rule: proportion of replications in which borrowing occurred, and decision accuracy, by validity of borrowing.', v.pipe(r3)))
    u = pd.read_csv(J('tables', 'TableR1_3e_underserved.csv')); u['method'] = u.method.map(NM)
    T.append(('Table S8. Underrepresented-stratum scenarios: performance and prespecified verdict for every scenario and method.', u.pipe(r3)))
    c = pd.read_csv(J('tables', 'TableS_posthoc_ce_comparators.csv')); c['method'] = c.method.map(NM)
    T.append(('Table S9. Post hoc sensitivity analysis: random-effects and common-effect RCT-only comparators fitted to the same simulated datasets.', c.pipe(r3)))
    c = pd.read_csv(J('tables', 'TableS_posthoc_ce_verdicts.csv')); c['method'] = c.method.map(NM); c['reference'] = c.reference.map(NM)
    T.append(('Table S10. Post hoc sensitivity analysis: prespecified verdict rules applied with each RCT-only comparator as reference.', c))
    T.append(('Table S11. Prospective design illustration: patients required for 80% power by baseline risk.', pd.read_csv(J('tables', 'TableR1_4_design_illustration.csv')).pipe(r3)))
    T.append(('Table S12. Prospective design illustration: precision and power for a prespecified subgroup.', pd.read_csv(J('tables', 'TableR1_4b_subgroup_precision.csv')).pipe(r3)))
    T.append(('Table S13. Magnesium: trial-level data (Li et al. 2007 dataset, metadat 1.6-0).', pd.read_csv(J('tables', 'TableR1_1b_magnesium_inputs.csv'))))
    tw = json.load(open(J('results', 'two_worlds_R1.json')))
    T.append(('Table S14. Two-world nonidentification example: mean estimate and bias of each method in two data-generating worlds that produce identical observable data (world A: no effect modification, observational bias -0.25; world B: effect modification -0.25, no bias).',
              pd.DataFrame([dict(Method=m, **{'Mean estimate': v['mean_est'], 'Bias, world A': v['bias_A'], 'Bias, world B': v['bias_B'], 'Sum of absolute biases': v['sum_abs_bias']})
                            for m, v in tw['methods'].items()]).pipe(r3)))
    T.append(('Table S15. Targeted validation of Stage C: prespecified verdicts against random-effects RCT-only by validity of borrowing (number of scenarios).',
              pd.read_csv(J('tables', 'TableG3_stagec_verdicts_by_validity.csv'))))
    T.append(('Table S16. Worked prospective design example (illustrative): precision for the effect in stratum U by enrolment share, with stratum hazard ratio 0.85 and hazard ratio 0.85 or 0.97 in the remaining patients.',
              pd.read_csv(J('tables', 'TableG3_design_stratum_precision.csv')).pipe(r3)))
    T.append(('Table S17. Worked prospective design example (illustrative): maximum event-equivalent contribution of discounted external evidence under a bias allowance, and the randomized stratum-U patients still required.',
              pd.read_csv(J('tables', 'TableG3_design_borrowing_cap.csv')).pipe(r3)))
    num = {int(re.match(r'Table S(\d+)\.', c).group(1)): (c, d) for c, d in T}
    seq = [1, 2, 4, 3, 5, 6, 7, 9, 10, 14, 8, 15, 11, 12, 16, 17, 13]
    T = [(re.sub(r'^Table S\d+\.', f'Table S{i}.', num[o][0]), num[o][1]) for i, o in enumerate(seq, 1)]
    return pb.join(f'{cap}\n\n{md(d.astype(str))}' for cap, d in T)
