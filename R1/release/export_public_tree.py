"""Export the standalone public KOTHA tree from a committed revision of bougtoir/wip (no working-tree files).

Usage: python export_public_tree.py REV OUTDIR [MANIFEST.csv]
Only the paths in INCLUDE are taken from rct-decomposition/R1 at REV; release/public_root/ at REV supplies the
repository root files. Nothing is pushed or published.
"""
import csv, hashlib, io, os, subprocess, sys, tarfile

SUB = "rct-decomposition/R1"
INCLUDE = [
    "code/kotha_borrow.py",
    "kotha_pkg/pyproject.toml", "kotha_pkg/LICENSE", "kotha_pkg/README.md", "kotha_pkg/CHANGELOG.md", "kotha_pkg/CITATION.cff",
    "kotha_pkg/src", "kotha_pkg/tests", "kotha_pkg/examples",
    "kotha_pkg/docs/INSTALL_WINDOWS.md", "kotha_pkg/docs/LOCAL_RUNNER.md", "kotha_pkg/docs/PRIVACY.md",
    "kotha_pkg/tools/make_schemas.py",
    "webapp/build.py", "webapp/requirements-build.txt", "webapp/src", "webapp/tests/test_build.py", "webapp/tests/test_notices.py", "webapp/third_party",
    "data/raw/software_s2/ACQUISITION_LEDGER_S2.csv", "data/raw/software_s2/licences",
]
EXCLUDED = [
    ("R1 manuscript, figures, results, research data and docs", "research working files; published separately with the article"),
    ("kotha_pkg/docs/logs, webapp/qc", "internal QC logs containing local machine paths"),
    ("kotha_pkg/tools/{package_audit.sh,make_examples.py,numerical_qc.py,r_crosscheck,s3*,s3r_*,s3w}", "validation tools that need the R1 research tree, R, or local paths; evidence kept in bougtoir/wip"),
    ("webapp/tests/browser_smoke.py", "Playwright harness with local default paths; evidence kept in bougtoir/wip"),
    ("data/raw/software_s4, data/raw/software_s5", "licence-evidence snapshots (GitHub API JSON with contributor e-mail addresses); hashes cited in NOTICES"),
    ("data/raw/software_s2/pyodide-0.26.4", "git-ignored runtime binaries; fetched and SHA-256-checked at build time"),
]

def archive(rev, paths):
    data = subprocess.run(["git", "archive", "--format=tar", rev, "--", *paths], check=True, capture_output=True).stdout
    return tarfile.open(fileobj=io.BytesIO(data))

def main(rev, out, manifest=None):
    rev = subprocess.run(["git", "rev-parse", rev], check=True, capture_output=True, text=True).stdout.strip()
    top = subprocess.run(["git", "rev-parse", "--show-toplevel"], check=True, capture_output=True, text=True).stdout.strip()
    out = os.path.abspath(out)
    manifest = os.path.abspath(manifest) if manifest else None
    os.chdir(top)
    if os.path.exists(out) and os.listdir(out):
        sys.exit(f"{out} is not empty")
    rows = []
    for prefix, paths, origin in ((SUB + "/", [f"{SUB}/{p}" for p in INCLUDE], "R1"), (SUB + "/release/public_root/", [SUB + "/release/public_root"], "public_root")):
        with archive(rev, paths) as tf:
            for m in tf.getmembers():
                if not m.isfile():
                    continue
                rel = m.name[len(prefix):]
                if origin == "R1" and "__pycache__" in rel:
                    continue
                b = tf.extractfile(m).read(); dst = os.path.join(out, rel)
                if os.path.exists(dst):
                    sys.exit(f"collision: {rel}")
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                with open(dst, "wb") as fh:
                    fh.write(b)
                if m.mode & 0o111:
                    os.chmod(dst, 0o755)
                rows.append((rel, len(b), hashlib.sha256(b).hexdigest(), f"{origin}:{m.name}"))
    prov = ["# Provenance", "", f"Exported from `bougtoir/wip` commit `{rev}`, subtree `{SUB}`, by",
            "`rct-decomposition/R1/release/export_public_tree.py` (from `git archive`, so only committed content).", "",
            "Included paths (relative to the subtree): " + ", ".join(f"`{p}`" for p in INCLUDE) + ".",
            "Repository root files come from `release/public_root/`.", "", "Not included:", ""]
    prov += [f"- {a}: {b}" for a, b in EXCLUDED]
    prov += ["", f"Frozen engine SHA-256: `7b7d07f4bf6e29833ea869e82db5141258a8408682aa2f3ddd1e6059a8a2e7ef`.",
             "Per-file SHA-256 of this export: `docs/EXPORT_MANIFEST.csv` (this file and the manifest itself excluded)."]
    p = os.path.join(out, "docs", "PROVENANCE.md"); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", newline="\n").write("\n".join(prov) + "\n")
    rows.sort()
    for target in filter(None, [os.path.join(out, "docs", "EXPORT_MANIFEST.csv"), manifest]):
        with open(target, "w", newline="") as fh:
            w = csv.writer(fh, lineterminator="\n"); w.writerow(["path", "bytes", "sha256", "origin"]); w.writerows(rows)
    print(f"exported {len(rows)} files from {rev} to {out}")

if __name__ == "__main__":
    main(*sys.argv[1:])
