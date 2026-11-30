"""Create the protocol's tampered-and-rehashed results (S3 protocol 1.2) from a genuine package result."""
import copy, json, sys, os
from kotha.contract import result_hash, input_hash
src, out = sys.argv[1], sys.argv[2]
r0 = json.load(open(src)); os.makedirs(out, exist_ok=True)
def save(name, r, rehash=True):
    if rehash: r["result_hash"] = result_hash(r)
    json.dump(r, open(os.path.join(out, name + ".json"), "w"), indent=1)
r = copy.deepcopy(r0); r["results"]["rct_only"]["ratio_median"] = 0.50; r["results"]["rct_only"]["P_lt_1"] = 0.999; save("F1_number_edited_rehashed", r)
r = copy.deepcopy(r0); r["settings"]["tau_prior"]["scale"] = 0.05; r["settings"]["robust_map_w_vague"] = [0.01]; save("F2_settings_edited_rehashed", r)
r = copy.deepcopy(r0); r["software"]["engine_sha256"] = "0" * 64; r["software"]["engine_matches_frozen_r1"] = False; save("F3_engine_hash_edited_rehashed", r)
r = copy.deepcopy(r0); sc = r["job"]["stage_c"]; sc["judgement"] = "credible"
sc["reasons"] = {k: "forged" for k in ("confounding", "treatment_definition", "outcome", "population", "negative_controls")}
r["job"]["input_hash"] = input_hash(r["job"]); r["input_hash"] = r["job"]["input_hash"]
r["results"]["borrowing"]["status"] = "supported_by_recorded_design_judgement"; r["results"]["borrowing"]["stage_c_judgement"] = "credible"; save("F4_stagec_upgraded_rehashed", r)
r = copy.deepcopy(r0); r["results"]["rct_only"]["ratio_median"] = 0.50; save("F0_number_edited_not_rehashed", r, rehash=False)
print(sorted(os.listdir(out)))
