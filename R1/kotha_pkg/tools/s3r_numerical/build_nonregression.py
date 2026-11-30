"""Build KOTHA_S3R_NUMERICAL_NONREGRESSION.csv.
Inputs: original S3 independent results (preserved unchanged, FAIL rows kept), the S3-R clean-clone rerun
(numerical_rerun.csv: package/hand/R refs; numerical_rerun<web>.csv: browser rows of the final web build),
the tau-truncation diagnostic, and the frozen engine / 869-entry ledger hashes."""
import csv, collections, hashlib, json, sys
s3_csv, rerun_csv, web_csv, diag_json, engine, ledger, out = sys.argv[1:8]
W = csv.writer(open(out, "w", newline=""))
W.writerow(["section", "case", "comparison", "quantity", "reference", "value", "abs_diff", "tolerance", "verdict", "note"])
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
for name, p, exp in (("frozen_engine_sha256", engine, "7b7d07f4bf6e29833ea869e82db5141258a8408682aa2f3ddd1e6059a8a2e7ef"),
                     ("numerical_ledger_R1_sha256", ledger, "291aca4a0d47deeaa82304d80fa8e13103315097b8aac958cb1de12a50edcdf0")):
    h = sha(p); W.writerow(["identity", "", name, "", exp, h, "", "byte-identical", "PASS" if h == exp else "FAIL", "S3 baseline vs S3-R head"])
n = len(json.load(open(ledger)))
W.writerow(["identity", "", "ledger_entries", "", 869, n, "", "exact", "PASS" if n == 869 else "FAIL", "top-level scientific entries"])
def summary(section, path, keep_web, note):
    rows = [r for r in csv.DictReader(open(path)) if r["comparison"].startswith("web") == keep_web]
    c = collections.Counter((r["comparison"], r["verdict"]) for r in rows)
    for (comp, v), k in sorted(c.items()):
        ds = [float(r["abs_diff"]) for r in rows if r["comparison"] == comp and r["verdict"] == v and r["abs_diff"] not in ("", "nan")]
        W.writerow([section + "_summary", "ALL", comp, f"n={k}", "", "", f"max={max(ds):.3e}" if ds else "non-numeric", "", v, note])
    for r in rows:
        if r["verdict"] != "PASS":
            W.writerow([section + "_fail_row", r["case"], r["comparison"], r["quantity"], r["reference"], r["value"], r["abs_diff"], r["tolerance"], r["verdict"], note])
summary("S3_original", s3_csv, False, "original S3 (commit 3b2df21); preserved unchanged, tolerances not widened")
summary("S3_original_web", s3_csv, True, "original S3 web rows; vs_CPython FAILs were input_hash mismatches from stage_c:null (D3)")
summary("S3R_rerun", rerun_csv, False, "S3-R clean clone; hand refs now run for all 11 cases (S3 ran a subset)")
summary("S3R_web", web_csv, True, "S3-R final web build, six Linux browser engines")
d = json.load(open(diag_json))
for case, v in d.items():
    for q in ("ratio_lo", "ratio_median", "ratio_hi"):
        a, b, g = v["quad_0_inf"]["rct_only"][q], v["quad_0_2"]["rct_only"][q], v["trap401_0_2"]["rct_only"][q]
        W.writerow(["tau_truncation_diagnostic", case, "quad(0,2) vs trap401(0,2)", "rct_only." + q, b, g, f"{abs(b-g):.3e}", "", "INFO", "grid error with the same [0,2] truncation"])
        W.writerow(["tau_truncation_diagnostic", case, "quad(0,inf) vs trap401(0,2)", "rct_only." + q, a, g, f"{abs(a-g):.3e}", "", "INFO", "truncation of HalfNormal(0.5) at 4*scale = 2 (engine design); dated protocol deviation 2026-11-22"])
