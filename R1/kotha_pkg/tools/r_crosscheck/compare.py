"""Compare packaged-engine outputs with bayesmeta / RBesT (tolerances: bayesmeta 1e-3, RBesT 1e-4, log scale)."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
a = json.load(open(os.path.join(H, "inputs_s2.json"))); b = json.load(open(os.path.join(H, "result_r_s2.json")))
rows = []
for n, c in a.items():
    r = b[n]
    d_bm = max(abs(c["package_rct_only"][k] - r["bayesmeta_rct_only"][k]) for k in ("mean", "sd", "lo", "median", "hi"))
    d_ext = max(abs(c["package_external"][k] - r["bayesmeta_external"][k]) for k in ("m_E", "V_E", "T2_E"))
    d_rb = max(abs(c["engine_tau0_robust_map_w05"][k] - r["rbest_tau0_robust_map_w05"][k]) for k in ("mean", "sd", "lo", "median", "hi", "post_inf_weight"))
    rows.append({"case": n, "bayesmeta_rct_only_max_abs": d_bm, "bayesmeta_external_max_abs": d_ext, "rbest_robust_map_max_abs": d_rb,
                 "pass_bayesmeta_1e-3": max(d_bm, d_ext) <= 1e-3, "pass_rbest_1e-4": d_rb <= 1e-4})
res = {"runtime_r": b["runtime"], "rows": rows, "all_pass": all(r["pass_bayesmeta_1e-3"] and r["pass_rbest_1e-4"] for r in rows)}
json.dump(res, open(os.path.join(H, "crosscheck_s2_summary.json"), "w"), indent=1); print(json.dumps(res, indent=1))
