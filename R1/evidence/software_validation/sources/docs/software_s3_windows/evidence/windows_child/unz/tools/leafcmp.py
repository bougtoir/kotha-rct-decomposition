"""Compare all leaves of two KOTHA result JSONs: numeric |d|<=1e-10, others exact; runtime/build metadata listed separately."""
import json, sys, csv, math
TOL = 1e-10
SKIP_PREFIX = ("software.runtime", "software.build", "created", "generated", "software.python", "software.platform", "software.numpy", "software.scipy")
def leaves(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from leaves(v, f"{p}.{k}" if p else k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from leaves(v, f"{p}[{i}]")
    else: yield p, o
def main(ref, new, out, label):
    A = dict(leaves(json.load(open(ref, encoding="utf-8")))); B = dict(leaves(json.load(open(new, encoding="utf-8"))))
    rows = []; nfail = 0; nnum = 0; nmeta = 0
    for k in sorted(set(A) | set(B)):
        a, b = A.get(k, "<missing>"), B.get(k, "<missing>")
        isnum = all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in (a, b))
        if isnum:
            nnum += 1
            d = 0.0 if (a == b or (isinstance(a, float) and isinstance(b, float) and math.isnan(a) and math.isnan(b))) else abs(a - b)
            st = "PASS" if d <= TOL else "FAIL"
        else:
            d = ""; st = "PASS" if a == b else "DIFF"
        meta = any(k.startswith(s) for s in SKIP_PREFIX) or "time" in k.split(".")[-1].lower() or "_at" in k.split(".")[-1]
        if st != "PASS" and meta: st = "META_DIFF_EXPECTED"; nmeta += 1
        elif st != "PASS": nfail += 1
        rows.append([label, k, repr(a), repr(b), d, st])
    with open(out, "a", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); 
        if fh.tell() == 0: w.writerow(["comparison", "leaf", "reference", "windows", "abs_diff", "status"])
        w.writerows(rows)
    print(f"{label}: leaves={len(rows)} numeric={nnum} fail_or_diff={nfail} meta_diff={nmeta} -> {'PASS' if nfail == 0 else 'FAIL'}")
    for r in rows:
        if r[5] not in ("PASS",): print("   ", r[5], r[1], r[2][:80], "|", r[3][:80])
if __name__ == "__main__": main(*sys.argv[1:5])
