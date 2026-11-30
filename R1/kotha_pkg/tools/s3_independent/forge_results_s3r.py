"""S3-R additional forged results (rehashed, so the hash check alone accepts them) plus genuine controls."""
import copy, json, os, sys
import kotha
from kotha.contract import input_hash
EX, OUT = sys.argv[1:3]; os.makedirs(OUT, exist_ok=True)
base = json.load(open(os.path.join(EX, "synthetic_credible_result.json")))
job = json.load(open(os.path.join(EX, "synthetic_credible_job.json")))
def rehash(r):
    r["result_hash"] = kotha.result_hash(r); return r
F = {}
r = copy.deepcopy(base); r["software"]["kotha_version"] = "9.9"; F["F5_version_rehashed"] = rehash(r)
r = copy.deepcopy(base); r["limitations"] = r["limitations"][:1]; F["F6_limitations_dropped_rehashed"] = rehash(r)
r = copy.deepcopy(base); r["results"]["rct_only"]["ratio_median"] += 1e-9; F["F7_tiny_1e-9_rehashed"] = rehash(r)
r = copy.deepcopy(base); r["results"]["borrowing"]["methods"] = r["results"]["borrowing"]["methods"][:-1]; F["F8_method_dropped_rehashed"] = rehash(r)
r = copy.deepcopy(base); r["results"]["rct_only"]["k"] = True; F["F9_type_changed_rehashed"] = rehash(r)
j = copy.deepcopy(job); j["stage_c"]["judgement"] = "not_credible"; j.pop("input_hash", None)
F["F10_stagec_changed_consistent_rerun"] = kotha.run_analysis(j)  # undetectable without the original job: (c) must say NOT CHECKED
F["G1_genuine_synthetic_credible"] = base
r = copy.deepcopy(base); r["software"]["runtime"]["access_path"] = "web-pyodide"; r["created_at"] = "2000-01-01T00:00:00+00:00"
F["G2_genuine_runtime_metadata_edited"] = rehash(r)
for k, v in F.items():
    json.dump(v, open(os.path.join(OUT, k + ".json"), "w"), indent=1)
for k in F:
    rec = kotha.verify_by_recomputation(F[k]); rj = kotha.verify_by_recomputation(F[k], job)
    print(f"{k:42s} no-job verified={rec['verified']!s:5s} b={rec['recomputation']['status']:8s} | with-original-job verified={rj['verified']!s:5s} c={rj['original_job']['status']}")
