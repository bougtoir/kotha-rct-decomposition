"""Package (CPython or Pyodide) vs R1 empirical outputs. Writes a JSON report."""
import json, os, sys
import pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); PKG = os.path.dirname(H); R1 = os.path.dirname(PKG)
sys.path.insert(0, os.path.join(PKG, "src"))
from kotha import run_analysis
from kotha.contract import verify_result
COLS = ["ratio_median", "ratio_lo", "ratio_hi", "post_mean_log", "post_sd_log", "P_lt_1", "P_lt_0.90", "P_lt_0.85", "P_lt_0.80", "borrowing_strength"]
TOL = 1e-9


def compare(case, job, access_path="python-api"):
    res = run_analysis(job, access_path=access_path)
    ref = pd.read_csv(os.path.join(R1, "results", f"{case}_borrowing_methods_R1.csv"))
    ref = ref[ref.rct_model.str.startswith("random") & ref.case.str.startswith(case)]
    ref = ref[~ref.case.str.contains("sensitivity|alt", regex=True)]
    assert ref.method.is_unique, ref.case.unique()
    ref = ref.set_index("method")
    emp = json.load(open(os.path.join(R1, "results", "empirical_results_R1.json")))[case]
    rows = [res["results"]["rct_only"]] + res["results"]["borrowing"]["methods"]
    maxd, n = 0.0, 0
    for r in rows:
        for c in COLS:
            d = abs(r[c] - float(ref.loc[r["method"], c])); maxd = max(maxd, d); n += 1
    ext = res["results"]["external_summary"]
    for k in ("m_E", "V_E", "T2_E"):
        d = abs(ext[k] - emp["external_summary"][k]); maxd = max(maxd, d); n += 1
    cd = res["results"]["conflict_diagnostics"]
    for k in ("z", "p"):
        d = abs(cd[k] - emp["compatibility"][k]); maxd = max(maxd, d); n += 1
    rc = res["results"]["rct_only"]
    d = abs(rc["info_fraction_dl"] - emp["info_fraction_fisher_0.85"]) if case == "statins" else abs(rc["info_fraction_fe"] - emp["info_fraction_fisher_large_trials_0.85"])
    maxd = max(maxd, d); n += 1
    tip = res["results"]["borrowing"]["tipping_alpha"]
    tip_ok = tip["0.975"] == emp["tipping_alpha_975"] and tip["0.95"] == emp["tipping_alpha_95"]
    return {"case": case, "n_values": n, "max_abs_diff": maxd, "tolerance": TOL, "pass_numeric": maxd <= TOL,
            "tipping": tip, "tipping_ref": [emp["tipping_alpha_975"], emp["tipping_alpha_95"]], "pass_tipping_exact": tip_ok,
            "integrity_errors": verify_result(res, job)}


if __name__ == "__main__":
    out = [compare(c, json.load(open(os.path.join(PKG, "examples", f"{c}_job.json")))) for c in ("statins", "magnesium")]
    print(json.dumps(out, indent=1))
    if len(sys.argv) > 1:
        json.dump(out, open(sys.argv[1], "w"), indent=1)
