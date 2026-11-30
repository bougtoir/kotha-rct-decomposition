#!/usr/bin/env bash
# S2 package build/install audit: hashes, contents, metadata, twine check, fresh-venv wheel smoke test.
set -euo pipefail
cd "$(dirname "$0")/.."
PY=${PY:-python3}; DEV=${DEV:-/home/ubuntu/venvs/kotha-dev/bin}
L=docs/logs/package_build_audit_s2.log; S=docs/logs/wheel_install_smoke.log
VER=${VER:-$(sed -n 's/^version = "\(.*\)"/\1/p' pyproject.toml)}
W=dist/kotha-$VER-py3-none-any.whl; T=dist/kotha-$VER.tar.gz
{ echo "== audit $(date -u +%FT%TZ)"; echo "== artefacts"; sha256sum dist/*; ls -l dist
  echo "== wheel contents"; unzip -l $W; echo "== sdist contents"; tar tzf $T
  echo "== METADATA"; unzip -p $W kotha-$VER.dist-info/METADATA | sed -n '1,20p'
  echo "== build_info"; unzip -p $W kotha/_build_info.json; echo
  echo "== engine sha in wheel"; unzip -p $W kotha/_engine/kotha_borrow.py | sha256sum
  echo "== engine sha in sdist"; tar xzf $T -O kotha-$VER/src/kotha/_engine/kotha_borrow.py | sha256sum
  echo "== frozen R1 engine"; sha256sum ../code/kotha_borrow.py
  echo "== twine check"; $DEV/twine check dist/*; } > $L 2>&1
V=$(mktemp -d)/venv; $PY -m venv "$V"; WD=$(mktemp -d)
{ echo "== fresh venv $(date -u +%FT%TZ) $($V/bin/python -V)"; $V/bin/pip install -q $W; $V/bin/pip freeze; $V/bin/kotha --version
  for n in statins magnesium synthetic_credible synthetic_not_credible; do
    cp examples/${n}_job.json "$WD/"
    $V/bin/kotha validate "$WD/${n}_job.json" | head -2
    $V/bin/kotha run "$WD/${n}_job.json" --output "$WD/${n}_r.json" --report "$WD/${n}_r.html" | tail -2
    $V/bin/kotha verify "$WD/${n}_r.json" --job "$WD/${n}_job.json"
    $V/bin/python - "$WD/${n}_r.json" examples/${n}_result.json $n <<'PYEOF'
import json, sys
a, b = (json.load(open(p)) for p in sys.argv[1:3])
def walk(x, y):
    if isinstance(x, dict): return max([walk(x[k], y[k]) for k in x] + [0])
    if isinstance(x, list): return max([walk(i, j) for i, j in zip(x, y)] + [0])
    if isinstance(x, (int, float)) and not isinstance(x, bool): return abs(x - y)
    return 0
s = a["software"]
print(sys.argv[3], "wheel-vs-example max_abs_diff", walk(a["results"], b["results"]), "input_hash_equal", a["input_hash"] == b["input_hash"],
      "engine", s["engine_sha256"][:16], "commit", s["build"]["source_commit"][:12], "dirty", s["build"]["source_dirty"], "path", s["runtime"]["access_path"])
PYEOF
  done; } > $S 2>&1
grep -E "PASSED|FAILED" $L; grep -E "max_abs|Error" $S
