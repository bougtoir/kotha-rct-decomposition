# Diagnostic (S3-R protocol deviation, dated 2026-11-22): separate tau-truncation from grid error in REF-Hquad vs engine.
# REF-H quad integrates tau over (0, inf); the engine grid is 401 points on [0, 4*0.5]. Here quad is restricted to (0, 2).
import json, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "s3_independent"))
import ref_hand
orig = ref_hand.integrate.quad
out = {}
for case in sys.argv[1:]:
    job = json.load(open(os.path.join(os.environ.get("CASES", "cases"), f"{case}_job.json")))
    ref_hand.integrate.quad = orig; full = ref_hand.reference(job, "quad")
    ref_hand.integrate.quad = lambda f, a, b, **k: orig(f, a, 2.0, **k); trunc = ref_hand.reference(job, "quad")
    g401 = ref_hand.reference(job, "trap401")
    out[case] = {"quad_0_inf": full, "quad_0_2": trunc, "trap401_0_2": g401}
json.dump(out, open("tau_trunc_diag.json", "w"), indent=1)
for c, d in out.items():
    for k in ("quad_0_inf", "quad_0_2", "trap401_0_2"):
        r = d[k]["rct_only"] if "rct_only" in d[k] else d[k]
        print(c, k, {q: r.get(q) for q in ("ratio_lo", "ratio_median", "ratio_hi")} if isinstance(r, dict) else list(d[k])[:8])
