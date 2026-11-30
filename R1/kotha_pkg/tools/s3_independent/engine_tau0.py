# engine evaluated at tau = 0 (fixed-effect RCT likelihood) for the RBesT comparison; uses the installed package's engine.
import json, sys, numpy as np
from kotha._engine import kotha_borrow as kb
from kotha.analysis import _split
job = json.load(open(sys.argv[1])); res = json.load(open(sys.argv[2]))
yR, sR, _, _ = _split(job); ext = res["results"]["external_summary"]
out = {}
for w in (0.2, 0.5, 0.8):
    mix, cw, *_ = kb.robust_map(yR, sR, ext, w_vague=w, tau=np.array([0.0]), logtau=np.array([0.0]))
    m, v = mix.moments(); q = mix.quantile([0.025, 0.5, 0.975])
    out[f"Robust MAP (w_vague={w})"] = {"post_mean_log": m, "post_sd_log": float(np.sqrt(v)), "ratio_lo": float(np.exp(q[0])), "ratio_median": float(np.exp(q[1])),
        "ratio_hi": float(np.exp(q[2])), "P_lt_1": float(mix.cdf(0.0)[0]), "P_lt_0.85": float(mix.cdf(np.log(0.85))[0]), "w_informative": float(cw[0])}
json.dump(out, open(sys.argv[3], "w"), indent=1)
