import json, sys, subprocess, pathlib, glob
ex = pathlib.Path("<local>")
def leaves(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from leaves(v, f"{p}.{k}" if p else k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from leaves(v, f"{p}[{i}]")
    else: yield p, o
print("env,job,numeric_leaves,max_abs_diff,input_hash_match")
for V in sorted([p for p in glob.glob("<local>") if pathlib.Path(p).is_dir()]):
    for job in sorted(ex.glob("*_job.json")):
        ref = ex / job.name.replace("_job.json", "_result.json")
        if not ref.exists(): continue
        out = pathlib.Path(V) / ("numcmp_" + ref.name)
        subprocess.run([V + "/bin/kotha", "run", str(job), "-o", str(out)], check=True, capture_output=True)
        a = dict(leaves(json.load(open(out)))); b = dict(leaves(json.load(open(ref))))
        n = 0; m = 0.0
        for k, v in b.items():
            if isinstance(v, (int, float)) and not isinstance(v, bool) and k in a and not k.startswith(("created_at", "software")):
                n += 1; m = max(m, abs(a[k] - v))
        ra, rb = json.load(open(out)), json.load(open(ref))
        print(f"{pathlib.Path(V).name},{job.name},{n},{m:.3e},{ra.get('input_hash')==rb.get('input_hash')}")
