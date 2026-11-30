"""S3 adversarial input / integrity tests against the installed kotha package (black-box via public API + CLI)."""
import copy, json, math, subprocess, sys, os, hashlib
from kotha.validate import validate_job
from kotha.analysis import run_analysis
from kotha.contract import verify_result, result_hash, input_hash, ContractError
from kotha import webapi
from kotha.report import render_html

EX, OUT = sys.argv[1], sys.argv[2]
base = json.load(open(os.path.join(EX, "synthetic_credible_job.json")))
res0 = run_analysis(copy.deepcopy(base), access_path="python-api", created_at="2026-11-22T00:00:00+00:00")
rows = []
def rec(test, expect, observed, ok, note=""):
    rows.append({"test": test, "expected": expect, "observed": observed, "verdict": "PASS" if ok else "FINDING", "note": note})
def codes(job):
    try: return sorted({e["code"] for e in validate_job(job)["errors"]})
    except Exception as e: return ["EXC:" + type(e).__name__]
def job_case(name, mut, expect_code):
    j = copy.deepcopy(base); j.pop("input_hash", None); mut(j); c = codes(j)
    ok = expect_code in c if expect_code else not c
    try:
        run_analysis(copy.deepcopy(j)); ran = "ran"
    except ContractError: ran = "rejected"
    except Exception as e: ran = "EXC:" + type(e).__name__
    rec("job:" + name, expect_code or "no error", f"{c} / run_analysis={ran}", ok and ((ran == "rejected") == bool(expect_code)))
def e0(j): return j["estimates"][0]
job_case("NaN estimate", lambda j: e0(j).__setitem__("estimate", float("nan")), "E_ESTIMATE_NONNUMERIC")
job_case("Infinity estimate", lambda j: e0(j).__setitem__("estimate", float("inf")), "E_ESTIMATE_NONNUMERIC")
job_case("boolean estimate", lambda j: e0(j).__setitem__("estimate", True), "E_ESTIMATE_NONNUMERIC")
job_case("numeric string estimate", lambda j: e0(j).__setitem__("estimate", "0.8"), "E_ESTIMATE_NONNUMERIC")
job_case("negative estimate", lambda j: e0(j).__setitem__("estimate", -0.8), "E_ESTIMATE_NONPOSITIVE")
job_case("zero estimate", lambda j: e0(j).__setitem__("estimate", 0.0), "E_ESTIMATE_NONPOSITIVE")
def ci(j, lo, hi, lvl):
    e = e0(j); e["se_log"] = None; e["ci_lower"], e["ci_upper"], e["ci_level"] = lo, hi, lvl
for lvl, code in ((1.5, "E_CI_LEVEL"), (0.0, "E_CI_LEVEL"), (95, "E_CI_LEVEL"), (1.0, "E_CI_LEVEL"), (True, "E_NONNUMERIC")):
    job_case(f"ci_level={lvl!r}", lambda j, l=lvl: ci(j, 0.5, 1.2, l), code)
job_case("CI reversed", lambda j: ci(j, 1.2, 0.5, 0.95), "E_CI_ORDER")
job_case("CI excludes estimate", lambda j: ci(j, 0.9, 1.2, 0.95) or e0(j).__setitem__("estimate", 0.5), "E_CI_EXCLUDES_ESTIMATE")
job_case("CI lower 0", lambda j: ci(j, 0.0, 1.2, 0.95), "E_CI_NONPOSITIVE")
job_case("CI incomplete", lambda j: ci(j, 0.5, None, 0.95), "E_CI_INCOMPLETE")
job_case("both SE and CI", lambda j: (ci(j, 0.5, 1.2, 0.95), e0(j).__setitem__("se_log", 0.2)), "E_PRECISION_BOTH")
job_case("no precision", lambda j: ci(j, None, None, None), "E_PRECISION_MISSING")
job_case("se_log=0", lambda j: e0(j).update(se_log=0.0, ci_lower=None, ci_upper=None, ci_level=None), "E_SE_INVALID")
job_case("se_log NaN", lambda j: e0(j).update(se_log=float("nan"), ci_lower=None, ci_upper=None, ci_level=None), "E_SE_INVALID")
job_case("mixed measures", lambda j: e0(j).__setitem__("effect_measure", "OR"), "E_MEASURE_MIXED")
job_case("invalid measure", lambda j: [e.__setitem__("effect_measure", "RD") for e in j["estimates"]] and j["target_estimand"].__setitem__("effect_measure", "RD"), "E_MEASURE_INVALID")
job_case("unknown role", lambda j: e0(j).__setitem__("role", "observational"), "E_ROLE")
job_case("no RCT", lambda j: [e.__setitem__("role", "external") for e in j["estimates"]], "E_NO_RCT")
job_case("no external", lambda j: [e.__setitem__("role", "rct") for e in j["estimates"]], "E_NO_EXTERNAL")
job_case("unknown top field", lambda j: j.__setitem__("prior", {"mu_sd": 1}), "E_UNKNOWN_FIELD")
job_case("unknown estimate field", lambda j: e0(j).__setitem__("weight", 1), "E_UNKNOWN_FIELD")
job_case("oversized label", lambda j: e0(j).__setitem__("label", "x" * 2001), "E_STRING_TOO_LONG")
job_case("schema_version 2.0", lambda j: j.__setitem__("schema_version", "2.0"), "E_VERSION")
job_case("tau prior scale altered", lambda j: j.__setitem__("settings", {**res0["settings"], "tau_prior": {"family": "halfnormal", "scale": 1.0}}), "E_SETTINGS")
job_case("w_vague altered", lambda j: j.__setitem__("settings", {**res0["settings"], "robust_map_w_vague": [0.9]}), "E_SETTINGS")
job_case("tipping step altered", lambda j: j.__setitem__("settings", {**res0["settings"], "tipping_alpha_step": 0.05}), "E_SETTINGS")
job_case("bad analysis_id", lambda j: j.__setitem__("analysis_id", "<script>"), "E_ID")
job_case("stale input_hash", lambda j: j.__setitem__("input_hash", "sha256:" + "0" * 64), "E_INPUT_HASH")
# duplicate labels and >50 rows: behaviour recorded, not prespecified as an error in S2
j = copy.deepcopy(base); j.pop("input_hash", None); j["estimates"][1]["label"] = j["estimates"][0]["label"]
rep = validate_job(j); rec("job:duplicate labels", "error or warning", str(sorted({x["code"] for x in rep["errors"] + rep["warnings"]})), bool(rep["errors"] or rep["warnings"]), "duplicate labels make report rows ambiguous")
j = copy.deepcopy(base); j.pop("input_hash", None); ex = [e for e in j["estimates"] if e["role"] == "external"][0]
j["estimates"] += [dict(ex, label=f"ext{i}") for i in range(51)]
rep = validate_job(j); rec("job:>50 rows", "W_ROWS warning", str(sorted({x["code"] for x in rep["warnings"]})), "W_ROWS" in {x["code"] for x in rep["warnings"]})
# Stage C transitions
def sc(name, stage, expect):
    j = copy.deepcopy(base); j.pop("input_hash", None); j["stage_c"] = stage; c = codes(j)
    ok = (expect in c) if expect else not c
    status = None
    if not c: status = run_analysis(j)["results"]["borrowing"]["status"]
    rec("stage_c:" + name, expect or "valid", f"{c} status={status}", ok)
full = copy.deepcopy(base.get("stage_c"))
rec("stage_c:fixture", "credible with all reasons", json.dumps(full)[:200], full and full.get("judgement") == "credible")
sc("credible, one reason blank", {**full, "reasons": {**full["reasons"], list(full["reasons"])[0]: ""}}, "E_STAGEC_REASON")
sc("credible, no assessor", {k: v for k, v in full.items() if k != "assessor"}, "E_STAGEC_ASSESSOR")
sc("credible, no date", {k: v for k, v in full.items() if k != "date"}, "E_STAGEC_ASSESSOR")
sc("judgement 'yes'", {**full, "judgement": "yes"}, "E_STAGEC_JUDGEMENT")
sc("judgement CREDIBLE (case)", {**full, "judgement": "CREDIBLE"}, "E_STAGEC_JUDGEMENT")
sc("reasons list", {**full, "reasons": ["ok"]}, "E_STAGEC_REASONS")
sc("unknown reason key", {**full, "reasons": {**full["reasons"], "vibes": "good"}}, "E_STAGEC_REASONS")
sc("unknown stage_c field", {**full, "auto_score": 1}, "E_UNKNOWN_FIELD")
sc("stage_c string", "credible", "E_STAGEC")
sc("not_credible no reason", {**full, "judgement": "not_credible", "reasons": {}}, "E_STAGEC_REASON")
sc("null judgement (draft)", {**full, "judgement": None}, None)
sc("absent", None, None)
# precedence: rct_only must not depend on externals or stage C
j2 = copy.deepcopy(base); j2.pop("input_hash", None)
for e in j2["estimates"]:
    if e["role"] == "external": e["estimate"] = 0.2
r2 = run_analysis(j2)
rec("precedence:RCT-only invariant to external values", "identical rct_only", str(r2["results"]["rct_only"] == res0["results"]["rct_only"]), r2["results"]["rct_only"] == res0["results"]["rct_only"])
rec("precedence:results.primary designates rct_only", "rct_only", str(res0["results"].get("primary")), res0["results"].get("primary") == "rct_only")
# hidden-answer / fixture detection: rename id and perturb
j3 = copy.deepcopy(base); j3.pop("input_hash", None); j3["analysis_id"] = "renamed-x"; j3["title"] = "other"
r3 = run_analysis(j3); same = r3["results"] == res0["results"]
rec("fixture-detection:rename id/title", "identical numbers", str(same), same)
j4 = copy.deepcopy(base); j4.pop("input_hash", None); e = e0(j4)
e["estimate"] *= 1.000001
r4 = run_analysis(j4); d = abs(r4["results"]["rct_only"]["post_mean_log"] - res0["results"]["rct_only"]["post_mean_log"])
rec("fixture-detection:perturb 1e-6", "small continuous change", f"{d:.3e}", 0 < d < 1e-5)
# result integrity
def vr(name, mut, expect, job=None):
    r = copy.deepcopy(res0); mut(r); c = sorted({x["code"] for x in verify_result(r, job)})
    ok = (expect in c) if expect else not c
    w = json.loads(json.dumps(webapi.import_result(json.dumps(r), json.dumps(job) if job else None))) if isinstance(webapi.import_result(json.dumps(r)), str) else webapi.import_result(json.dumps(r), json.dumps(job) if job else None)
    rec("result:" + name, expect or "accepted", f"{c}", ok)
def setv(r, v): r["results"]["rct_only"]["post_mean_log"] = v
vr("untouched", lambda r: None, None)
vr("value edited, hash stale", lambda r: setv(r, 0.0), "E_RESULT_HASH")
vr("value edited, hash recomputed (forgery)", lambda r: (setv(r, 0.0), r.__setitem__("result_hash", result_hash(r))), None)
vr("embedded job edited, hashes stale", lambda r: r["job"]["estimates"][0].__setitem__("estimate", 0.1), "E_INPUT_HASH")
def jobforge(r):
    r["job"]["estimates"][0]["estimate"] = 0.1; r["job"]["input_hash"] = input_hash(r["job"]); r["input_hash"] = input_hash(r["job"]); r["result_hash"] = result_hash(r)
vr("embedded job edited, all hashes recomputed", jobforge, None)
vr("result vs different session job", lambda r: None, "E_INPUT_HASH", job=j2)
vr("schema_version 9.9", lambda r: r.__setitem__("schema_version", "9.9"), "E_VERSION")
vr("kotha_version altered, rehashed", lambda r: (r["software"].__setitem__("kotha_version", "9.9.9"), r.__setitem__("result_hash", result_hash(r))), "E_SOFTWARE")
vr("engine_sha256 altered, rehashed", lambda r: (r["software"].__setitem__("engine_sha256", "0" * 64), r.__setitem__("result_hash", result_hash(r))), "E_ENGINE")
vr("engine_matches_frozen_r1 false, rehashed", lambda r: (r["software"].__setitem__("engine_matches_frozen_r1", False), r.__setitem__("result_hash", result_hash(r))), "E_ENGINE")
vr("settings altered, rehashed", lambda r: (r["settings"].__setitem__("robust_map_w_vague", [0.9]), r.__setitem__("result_hash", result_hash(r))), "E_SETTINGS")
vr("limitations removed, rehashed", lambda r: (r.__setitem__("limitations", []), r.__setitem__("result_hash", result_hash(r))), "E_LIMITATIONS")
vr("analysis_id mismatch", lambda r: (r.__setitem__("analysis_id", "other"), r.__setitem__("result_hash", result_hash(r))), "E_ANALYSIS_ID")
vr("NaN injected, rehash attempt", lambda r: setv(r, float("nan")), "E_RESULT_CONTENT")
# report escaping
j5 = copy.deepcopy(base); j5.pop("input_hash", None); e0(j5)["label"] = '<img src=x onerror=alert(1)>'; j5["title"] = "<script>alert(1)</script>"
h = render_html(run_analysis(j5))
rec("report:HTML escaping", "no raw tags", str(("<script>alert" in h, "<img src=x" in h)), "<script>alert" not in h and "<img src=x" not in h)
# CLI exit codes
import tempfile
td = tempfile.mkdtemp(); bad = os.path.join(td, "bad.json"); jj = copy.deepcopy(base); e0(jj)["estimate"] = -1; json.dump(jj, open(bad, "w"))
p = subprocess.run(["kotha", "validate", bad], capture_output=True, text=True); rec("cli:validate invalid exit code", "nonzero", str(p.returncode), p.returncode != 0)
p = subprocess.run(["kotha", "run", bad, "-o", os.path.join(td, "o.json")], capture_output=True, text=True); rec("cli:run invalid exit code + no output file", "nonzero, no file", f"{p.returncode}, file={os.path.exists(os.path.join(td,'o.json'))}", p.returncode != 0 and not os.path.exists(os.path.join(td, "o.json")))
r = copy.deepcopy(res0); setv(r, 0.0); rf = os.path.join(td, "t.json"); json.dump(r, open(rf, "w"))
p = subprocess.run(["kotha", "verify", rf], capture_output=True, text=True); rec("cli:verify tampered exit code", "nonzero", str(p.returncode), p.returncode != 0)
p = subprocess.run(["kotha", "validate", os.path.join(td, "missing.json")], capture_output=True, text=True); rec("cli:missing file", "nonzero, no traceback", f"{p.returncode}, traceback={'Traceback' in p.stderr}", p.returncode != 0 and "Traceback" not in p.stderr)
open(os.path.join(td, "garbage.json"), "w").write("{not json")
p = subprocess.run(["kotha", "validate", os.path.join(td, "garbage.json")], capture_output=True, text=True); rec("cli:malformed JSON", "nonzero, no traceback", f"{p.returncode}, traceback={'Traceback' in p.stderr}", p.returncode != 0 and "Traceback" not in p.stderr)
import csv
with open(OUT, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(f"{sum(r['verdict']=='PASS' for r in rows)} PASS / {sum(r['verdict']=='FINDING' for r in rows)} FINDING of {len(rows)}")
for r in rows:
    if r["verdict"] != "PASS": print("FINDING", r["test"], "| expected", r["expected"], "| observed", r["observed"])
