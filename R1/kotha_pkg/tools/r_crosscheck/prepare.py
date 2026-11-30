"""S2 cross-check inputs: package-converted log effects + packaged-engine outputs for the four fixtures."""
import json, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); PKG = os.path.dirname(os.path.dirname(H))
sys.path.insert(0, os.path.join(PKG, "src"))
import kotha
from kotha.analysis import log_effect
from kotha._engine import kotha_borrow as kb

out = {}
for n in ("statins", "magnesium", "synthetic_credible", "synthetic_not_credible"):
    job = kotha.load_job(os.path.join(PKG, "examples", f"{n}_job.json")); res = kotha.run_analysis(job)["results"]
    R = [log_effect(e) for e in job["estimates"] if e["role"] == "rct"]; E = [log_effect(e) for e in job["estimates"] if e["role"] == "external"]
    yR, sR = np.array([r[0] for r in R]), np.array([r[1] for r in R]); yE, sE = np.array([e[0] for e in E]), np.array([e[1] for e in E])
    ext = kb.external_summary(yE, sE)
    zm, zcw, *_ = kb.robust_map(yR, sR, ext, w_vague=0.5, tau_prior=("zero", 0))
    q = lambda m: {k: float(v) for k, v in kb.summarise(m).items() if k in ("mean", "sd", "lo", "median", "hi")}
    ro = res["rct_only"]
    out[n] = {"yR": yR.tolist(), "sR": sR.tolist(), "yE": yE.tolist(), "sE": sE.tolist(),
              "package_rct_only": {"mean": ro["post_mean_log"], "sd": ro["post_sd_log"], "lo": float(np.log(ro["ratio_lo"])),
                                   "median": float(np.log(ro["ratio_median"])), "hi": float(np.log(ro["ratio_hi"]))},
              "package_external": {k: res["external_summary"][k] for k in ("m_E", "V_E", "T2_E")},
              "engine_tau0_robust_map_w05": {**q(zm), "post_inf_weight": float(zcw[0])}}
json.dump(out, open(os.path.join(H, "inputs_s2.json"), "w"), indent=1)
print("ok")
