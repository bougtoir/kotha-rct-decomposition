"""S3-W: check Windows-produced result JSONs on Linux.
Usage: compare_windows.py OUT_CSV EXAMPLES_DIR WINDOWS_RESULT.json [...]
(1) kotha.verify recomputation on Linux (numeric |d| <= 1e-10, other fields exact except UNVERIFIED_PATHS);
(2) same, with the repository example job as the independently supplied original job when the analysis_id matches one."""
import csv, glob, json, os, sys
from kotha import verify
out, exdir, files = sys.argv[1], sys.argv[2], sys.argv[3:]
jobs = {}
for j in glob.glob(os.path.join(exdir, "*_job.json")):
    jobs[os.path.basename(j)[:-9]] = json.load(open(j, encoding="utf-8"))
rows = []
for f in files:
    try:
        w = json.load(open(f, encoding="utf-8-sig"))
    except ValueError:
        continue  # deliberately malformed input files
    if "results" not in w or "job" not in w:
        continue  # job files
    a = verify.verify_by_recomputation(w)
    lbl = next((k for k, j in jobs.items() if j.get("analysis_id") == w.get("analysis_id")), "")
    b = verify.verify_by_recomputation(w, job=jobs[lbl]) if lbl else None
    rows.append([os.path.join(os.path.basename(os.path.dirname(f)), os.path.basename(f)), w.get("analysis_id"), w.get("input_hash"), w.get("software", {}).get("engine_sha256", ""),
                 a["integrity"]["status"], a["recomputation"]["status"], a["recomputation"]["n_numeric"], a["recomputation"]["max_abs_diff"],
                 lbl, b["original_job"]["status"] if b else "not_supplied", a["verified"], b["verified"] if b else ""])
with open(out, "w", newline="", encoding="utf-8") as fh:
    c = csv.writer(fh)
    c.writerow(["file", "analysis_id", "input_hash", "engine_sha256", "integrity", "recomputation_on_linux", "n_numeric", "max_abs_diff",
                "original_job", "original_job_comparison", "verified_without_job", "verified_with_job"])
    c.writerows(rows)
print(open(out, encoding="utf-8").read())
