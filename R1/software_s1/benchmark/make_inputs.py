import os, sys, json
import numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); R1 = os.path.dirname(os.path.dirname(H))
sys.path.insert(0, os.path.join(R1, 'code'))
from empirical_R1 import se_from_ci, log_or, D
st = pd.read_csv(os.path.join(D, 'statins_rct_R1.csv')); ob = pd.read_csv(os.path.join(D, 'statins_obs_R1.csv'))
ob = ob[ob.primary_analysis == 'yes']
li = pd.read_csv(os.path.join(D, 'magnesium_li2007_R1.csv')).sort_values(['year', 'id']).reset_index(drop=True)
y, s = log_or(li.e_treat, li.n_treat, li.e_ctrl, li.n_ctrl); big = li.large_trial.values
cases = {
 'statins': dict(yR=np.log(st.hr.values).tolist(), sR=se_from_ci(st.hr_lo, st.hr_hi, st.ci_level).values.tolist(),
                 yE=np.log(ob.hr.values).tolist(), sE=se_from_ci(ob.hr_lo, ob.hr_hi, ob.ci_level).values.tolist(), scale='HR'),
 'magnesium_large_vs_small': dict(yR=y[big].tolist(), sR=s[big].tolist(), yE=y[~big].tolist(), sE=s[~big].tolist(), scale='OR'),
 'synthetic_compatible': dict(yR=[-0.05, 0.0], sR=[0.05, 0.06], yE=[-0.08, -0.02, -0.05], sE=[0.04, 0.05, 0.06], scale='HR'),
 'synthetic_conflict': dict(yR=[-0.05, 0.0], sR=[0.05, 0.06], yE=[-0.9, -1.1, -0.8], sE=[0.08, 0.1, 0.09], scale='HR'),
}
json.dump(cases, open(os.path.join(H, 'inputs_s1.json'), 'w'), indent=1)
print({k: len(v['yR']) for k, v in cases.items()})
