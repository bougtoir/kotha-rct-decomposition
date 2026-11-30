#!/bin/bash
# S3-R: fresh venv install of clean-built wheel and sdist on Python 3.10-3.13 (Linux): tests, CLI run/verify/report, forged F0-F4, CLI input errors
SRC=/home/ubuntu/s3r/clean/rct-decomposition/R1/kotha_pkg
WHL=$(ls $SRC/dist/*.whl); SD=$(ls $SRC/dist/*.tar.gz)
OUT=/home/ubuntu/s3r/pkgmatrix; FG=/home/ubuntu/s3work/forged
echo "python,artifact,install_rc,install_s,numpy,scipy,version_out,pytest_summary,cli_run_rc,cli_verify_rc,cli_verify_last,cli_report_rc,forged_rcs,missing_file_rc,bad_json_rc,traceback_seen,result_numeric_maxabs_vs_example" > $OUT/matrix.csv
for PY in /usr/bin/python3.10 ~/.local/bin/python3.11 ~/.local/bin/python3.12 ~/.local/bin/python3.13; do
 for ART in wheel sdist; do
  V=$OUT/venv-$(basename $PY)-$ART; rm -rf $V $V.work; $PY -m venv $V
  F=$WHL; [ $ART = sdist ] && F=$SD
  t0=$(date +%s.%N); PIP_NO_CACHE_DIR=1 $V/bin/pip install -q "$F" pytest jsonschema > $V.install.log 2>&1; irc=$?; t1=$(date +%s.%N)
  np=$($V/bin/python -c "import numpy;print(numpy.__version__)" 2>/dev/null); sp=$($V/bin/python -c "import scipy;print(scipy.__version__)" 2>/dev/null)
  vo=$(cd /tmp && $V/bin/kotha --version 2>&1)
  pt=$(cd $SRC && $V/bin/python -m pytest -q -p no:cacheprovider tests 2>&1 | tail -1)
  W=$V.work; mkdir -p $W; cd $W
  $V/bin/kotha run $SRC/examples/statins_job.json -o statins_result.json > run.log 2>&1; crc=$?
  $V/bin/kotha verify statins_result.json --job $SRC/examples/statins_job.json > verify.log 2>&1; vfrc=$?; vl=$(tail -1 verify.log)
  $V/bin/kotha report statins_result.json -o statins_report.html > report.log 2>&1; rrc=$?
  fr=""; for f in $FG/F*.json; do $V/bin/kotha verify $f > forged_$(basename $f .json).log 2>&1; rc=$?; fr="$fr$(basename $f .json | cut -d_ -f1)=$rc "; done
  $V/bin/kotha verify nonexistent.json > missing.log 2>&1; mrc=$?
  echo "{bad" > bad.json; $V/bin/kotha validate bad.json > badjson.log 2>&1; brc=$?
  tb=$(cat missing.log badjson.log | grep -c Traceback)
  cmp=$(/usr/bin/python3 - "$W/statins_result.json" "$SRC/examples/statins_result.json" <<'PY'
import json,sys
a=json.load(open(sys.argv[1]))["results"]; b=json.load(open(sys.argv[2]))["results"]
m=[0.0]
def walk(x,y):
    if isinstance(x,dict): [walk(x[k],y[k]) for k in x]
    elif isinstance(x,list): [walk(p,q) for p,q in zip(x,y)]
    elif isinstance(x,float): m[0]=max(m[0],abs(x-y))
walk(a,b); print("%.3g"%m[0])
PY
)
  cd $OUT
  echo "$(basename $PY),$ART,$irc,$(echo "$t1-$t0"|bc),$np,$sp,\"$vo\",\"$pt\",$crc,$vfrc,\"$vl\",$rrc,\"$fr\",$mrc,$brc,$tb,$cmp" >> $OUT/matrix.csv
 done
done
echo MATRIX_DONE
