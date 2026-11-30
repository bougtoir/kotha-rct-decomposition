"""S3 comparison of package/browser outputs with independent references, using the prespecified tolerances."""
import json, glob, os, sys, csv
S3OUT, BROUT, R1 = sys.argv[1:4]
TOL = {"H401": 1e-8, "Hquad": 1e-3, "BM": 1e-3, "RB": 1e-4, "R1": 1e-9, "WEB_CPY": 1e-10}
FIELDS = ["post_mean_log", "post_sd_log", "ratio_lo", "ratio_median", "ratio_hi", "P_lt_1", "P_lt_0.90", "P_lt_0.85", "P_lt_0.80"]
rows = []
def add(case, comp, qty, ref, val, tol):
    if ref is None or val is None:
        rows.append([case, comp, qty, ref, val, "", tol, "NA"]); return
    d = abs(ref - val); rows.append([case, comp, qty, repr(ref), repr(val), f"{d:.3e}", tol, "PASS" if d <= tol else "FAIL"])
def pkg_methods(r):
    return {m["method"]: m for m in r["results"]["borrowing"]["methods"]}
def cmp_ref(case, comp, ref, pkg, tol):
    R = pkg["results"]
    for f in FIELDS:
        add(case, comp, "rct_only." + f, ref["rct_only"].get(f), R["rct_only"][f], tol)
    for k in ("m_E", "V_E", "T2_E"):
        add(case, comp, "external." + k, ref["external_summary"].get(k), R["external_summary"][k], tol)
    if "conflict_diagnostics" in ref:
        for k in ("z", "p"): add(case, comp, "conflict." + k, ref["conflict_diagnostics"][k], R["conflict_diagnostics"][k], tol)
    if "rct_info" in ref:
        for k, v in ref["rct_info"].items():
            add(case, comp, "rct_info." + k, v, R["rct_only"].get(k), tol)
    pm = pkg_methods(pkg)
    for name, d in ref.get("methods", {}).items():
        for k, v in d.items(): add(case, comp, name + "." + k, v, pm[name][k], tol)
    for thr, t in ref.get("tipping_alpha", {}).items():
        a, b = t["alpha"], R["borrowing"]["tipping_alpha"][thr]
        ok = a == b; br = True
        if a is not None and t.get("P_at_prev") is not None: br = t["P_at_prev"] < float(thr) <= t["P_at_alpha"]
        rows.append([case, comp, f"tipping_alpha[{thr}]", a, b, "", "exact+bracket", "PASS" if ok and br else "FAIL"])
for pf in sorted(glob.glob(os.path.join(S3OUT, "*_pkg_result.json"))):
    case = os.path.basename(pf)[:-len("_pkg_result.json")]; pkg = json.load(open(pf))
    for tag, comp in (("trap401", "H401"), ("quad", "Hquad")):
        f = os.path.join(S3OUT, f"{case}_ref_{tag}.json")
        if os.path.exists(f): cmp_ref(case, "pkg_vs_REF-" + comp, json.load(open(f)), pkg, TOL[comp])
    f = os.path.join(S3OUT, f"{case}_ref_R.json")
    if os.path.exists(f):
        r = json.load(open(f)); R = pkg["results"]
        for fld in FIELDS: add(case, "pkg_vs_REF-BM", "rct_only." + fld, r["rct_only"][fld], R["rct_only"][fld], TOL["BM"])
        for k in ("m_E", "V_E", "T2_E"): add(case, "pkg_vs_REF-BM", "external." + k, r["external_summary"][k], R["external_summary"][k], TOL["BM"])
        for k in ("dl_tau2", "fisher_information_dl", "fisher_information_fe"):
            add(case, "pkg_vs_REF-metafor", "rct_info." + k, r["rct_info"][k], R["rct_only"][k], 1e-8 * max(1, abs(r["rct_info"][k])))
        f0 = os.path.join(S3OUT, f"{case}_engine_tau0.json")
        if os.path.exists(f0):
            e0 = json.load(open(f0))
            for name, d in r["rbest_tau0"].items():
                for k, v in d.items(): add(case, "engine_tau0_vs_REF-RB", name + "." + k, v, e0[name][k], TOL["RB"])
    for wf in sorted(glob.glob(os.path.join(BROUT, f"*__{case}_web_result.json"))):
        bid = os.path.basename(wf).split("__")[0]; web = json.load(open(wf))
        m = [0.0]
        def walk(x, y):
            if isinstance(x, dict): [walk(x[k], y[k]) for k in x if k in y]
            elif isinstance(x, list): [walk(p, q) for p, q in zip(x, y)]
            elif isinstance(x, float) and isinstance(y, (int, float)): m[0] = max(m[0], abs(x - y))
        walk(pkg["results"], web["results"])
        same_hash = web["input_hash"] == pkg["input_hash"]
        rows.append([case, f"web[{bid}]_vs_CPython", "max_abs_all_numeric_results; input_hash_equal=" + str(same_hash), "", "", f"{m[0]:.3e}", TOL["WEB_CPY"], "PASS" if m[0] <= TOL["WEB_CPY"] and same_hash else "FAIL"])
        if case in ("statins", "magnesium"):
            r1 = {}
            for row in csv.DictReader(open(os.path.join(R1, f"results/{case}_borrowing_methods_R1.csv"))):
                if row["rct_model"].startswith("random-effects"): r1[row["method"]] = row
            wm = {x["method"]: x for x in web["results"]["borrowing"]["methods"]}; wm["RCT-only (Bayesian RE)"] = web["results"]["rct_only"]
            for name, row in r1.items():
                if name not in wm: rows.append([case, f"web[{bid}]_vs_R1", name, "in R1", "absent in web", "", "", "NOTE"]); continue
                for k in FIELDS + ["borrowing_strength"]:
                    add(case, f"web[{bid}]_vs_R1csv", name + "." + k, float(row[k]), wm[name][k], TOL["R1"])
w = csv.writer(sys.stdout); w.writerow(["case", "comparison", "quantity", "reference", "value", "abs_diff", "tolerance", "verdict"]); w.writerows(rows)
