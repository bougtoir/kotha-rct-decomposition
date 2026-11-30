#!/usr/bin/env python3
"""Gate 3F sensitivity: alternative Mozaffarian 2004 estimands from the full text (Table 2 and p.1127).

The primary extraction (abstract-designated propensity-stratified HR 0.52) is unchanged; this script only
re-runs the statin borrowing summaries with each alternative Mozaffarian estimate or with Mozaffarian removed.
"""
import os
import numpy as np, pandas as pd
import empirical_R1 as E
import kotha_borrow as kb

ALT = [('primary: PS-stratified HR 0.52 (0.30-0.89)', (0.52, 0.30, 0.89)),
       ('model 2 extensively adjusted HR 0.44 (0.26-0.75)', (0.44, 0.26, 0.75)),
       ('Cox adjusted for PS HR 0.43 (0.25-0.72)', (0.43, 0.25, 0.72)),
       ('model 1 adjusted HR 0.38 (0.23-0.65)', (0.38, 0.23, 0.65)),
       ('Mozaffarian removed', None)]


def main():
    rct = pd.read_csv(os.path.join(E.D, 'statins_rct_R1.csv'))
    obs = pd.read_csv(os.path.join(E.D, 'statins_obs_R1.csv')); obs = obs[obs.primary_analysis == 'yes'].copy()
    yR = np.log(rct.hr.values); sR = E.se_from_ci(rct.hr_lo, rct.hr_hi, rct.ci_level).values
    m0, *_ = kb.rct_only(yR, sR, tau_prior=E.TAU_PRIOR); v0 = m0.moments()[1]
    rows = []
    for lab, v in ALT:
        d = obs.copy()
        if v is None:
            d = d[d.source_id != 'Mozaffarian 2004']
        else:
            d.loc[d.source_id == 'Mozaffarian 2004', ['hr', 'hr_lo', 'hr_hi']] = v
        e = kb.external_summary(np.log(d.hr.values), E.se_from_ci(d.hr_lo, d.hr_hi, d.ci_level).values, tau_prior=E.TAU_PRIOR)
        c = kb.compatibility(m0.moments()[0], v0, e)
        m, cw, *_ = kb.robust_map(yR, sR, e, w_vague=0.5, tau_prior=E.TAU_PRIOR); s = kb.summarise(m)
        rows.append({'mozaffarian_input': lab, 'moz_hr': v[0] if v else None, 'moz_lo': v[1] if v else None, 'moz_hi': v[2] if v else None, 'k_obs': len(d), 'ext_HR': E.ex(e['m_E']), 'compat_p': c['p'],
                     'rMAP_HR': E.ex(s['median']), 'rMAP_lo': E.ex(s['lo']), 'rMAP_hi': E.ex(s['hi']),
                     'rMAP_P_lt_1': s['p_lt_1.00'], 'rMAP_weight_informative': float(cw[0]),
                     'tipping_alpha_975': E.tipping_alpha(yR, sR, e, 0.975)})
    out = pd.DataFrame(rows); out.to_csv(os.path.join(E.RES, 'gate3f_mozaffarian_sensitivity_R1.csv'), index=False)
    print(out.to_string())


if __name__ == '__main__':
    main()
