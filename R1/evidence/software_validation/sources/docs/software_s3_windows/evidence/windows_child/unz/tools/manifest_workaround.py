"""Out-of-tree workaround for the Windows build.py KeyError: writes dist/manifest.json exactly as build.py would, but with POSIX ('/') relative keys."""
import hashlib, json, os, sys
R1 = sys.argv[1]; DIST = os.path.join(R1, "webapp", "dist")
sys.path.insert(0, os.path.join(R1, "kotha_pkg", "build", "stage", "src"))
from kotha.analysis import __version__, FROZEN_ENGINE_SHA256
from kotha.contract import SCHEMA_VERSION
info = json.load(open(os.path.join(R1, "kotha_pkg", "build", "stage", "src", "kotha", "_build_info.json")))
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
files = {}
for d, _, fs in os.walk(DIST):
    for f in fs:
        p = os.path.join(d, f); files[os.path.relpath(p, DIST).replace(os.sep, "/")] = {"bytes": os.path.getsize(p), "sha256": sha(p)}
wheel = [f for f in os.listdir(os.path.join(DIST, "downloads"))][0]
man = {"kotha_version": __version__, "schema_version": SCHEMA_VERSION, "engine_sha256": FROZEN_ENGINE_SHA256,
       "source_commit": info["source_commit"], "source_dirty": info["source_dirty"], "pyodide_version": "0.26.4",
       "kotha_src_zip_sha256": files["py/kotha-src.zip"]["sha256"], "wheel": wheel, "files": dict(sorted(files.items()))}
json.dump(man, open(os.path.join(DIST, "manifest.json"), "w"), indent=1)
print(json.dumps({k: v for k, v in man.items() if k != "files"}, indent=1), "\nfiles:", len(files))
