#!/usr/bin/env bash
# S5 clean-environment matrix on the staged public tree (Linux only)
set -u; K=<local>; O=<local>; rm -rf $O; mkdir -p $O
W=$K/kotha_pkg/dist/kotha-0.2.0rc1-py3-none-any.whl; T=$K/kotha_pkg/dist/kotha-0.2.0rc1.tar.gz
for v in 3.10 3.11 3.12 3.13; do for kind in wheel sdist; do
  d=$O/py${v}_$kind; uv venv -q --python $v $d >/dev/null 2>&1 || { echo "$v $kind venv FAIL"; continue; }
  art=$W; [ $kind = sdist ] && art=$T
  uv pip install -q --python $d/bin/python "$art" "pytest>=7" "jsonschema>=4" > $d.install.log 2>&1 || { echo "$v $kind install FAIL"; continue; }
  (cd $O && $d/bin/python -m pytest -q -p no:cacheprovider $K/kotha_pkg/tests $K/webapp/tests/test_build.py > $d.pytest.log 2>&1); rc=$?
  ver=$($d/bin/kotha --version); pyv=$($d/bin/python -c 'import sys;print(sys.version.split()[0])')
  eng=$($d/bin/python -c 'import kotha.analysis as a;print(a.engine_sha256()==a.FROZEN_ENGINE_SHA256)')
  ex=$K/kotha_pkg/examples; r=0
  for j in statins magnesium synthetic_credible synthetic_not_credible; do
    $d/bin/kotha run $ex/${j}_job.json --output $d/$j.json --report $d/$j.html >/dev/null 2>&1 || r=1
    $d/bin/kotha verify $d/$j.json --job $ex/${j}_job.json >/dev/null 2>&1 || r=1
    $d/bin/kotha verify $ex/${j}_result.json --job $ex/${j}_job.json >/dev/null 2>&1 || r=1
  done
  echo "py=$pyv kind=$kind pytest_rc=$rc $(tail -1 $d.pytest.log) | $ver | engine_ok=$eng | run/verify_rc=$r"
done; done
