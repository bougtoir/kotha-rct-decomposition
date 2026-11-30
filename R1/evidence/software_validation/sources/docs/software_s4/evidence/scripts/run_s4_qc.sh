#!/bin/bash
# S4 Linux QC on the fresh clone (core.autocrlf=true sparse checkout of the S4 commit); NOT native Windows
set -u
S=<local>; C=<local>; T=$C/kotha_pkg/tools/s3_independent
SRC=$C/kotha_pkg; WHL=$(ls $SRC/dist/*.whl); SD=$(ls $SRC/dist/*.tar.gz); cd $S; : > done.log
echo "head=$(git -C $C rev-parse HEAD) dirty=$(git -C $C status --porcelain | wc -l)" >> done.log
sha256sum $C/code/kotha_borrow.py $SRC/src/kotha/_engine/kotha_borrow.py $C/results/numerical_ledger_R1.json <local> > hashes.txt
cmp $C/results/numerical_ledger_R1.json <local> && echo "ledger byte-identical to working tree" >> hashes.txt
python3 -c "import json;d=json.load(open('$C/results/numerical_ledger_R1.json'));print('ledger entries',len(d))" >> hashes.txt
# A. forged set from the 0.2.0rc1 example results: F0-F4 from synthetic_not_credible, F5-F10/G1/G2 from synthetic_credible (as in S3-R)
V0=$S/venv-forge; rm -rf $V0; python3.10 -m venv $V0 && $V0/bin/pip -q install $WHL
rm -rf forged; $V0/bin/python $T/forge_results.py $SRC/examples/synthetic_not_credible_result.json forged > forge.log 2>&1
$V0/bin/python $T/forge_results_s3r.py $SRC/examples forged >> forge.log 2>&1; echo "forge rc=$?" >> done.log
# B. package matrix
M=$S/pkgmatrix; mkdir -p $M
echo "python,artifact,install_rc,numpy,scipy,version_out,pytest_summary,build_tests,cli_run_rc,cli_verify_rc,cli_report_rc,forged_rcs_no_job,F10_with_job_rc,missing_file_rc,bad_json_rc,traceback_seen,jp_cp1252_run_rc,jp_cp1252_files,bom_validate_rc,result_numeric_maxabs_vs_example" > $M/matrix.csv
for PY in /usr/bin/python3.10 ~/.local/bin/python3.11 ~/.local/bin/python3.12 ~/.local/bin/python3.13; do for ART in wheel sdist; do
  V=$M/venv-$(basename $PY)-$ART; rm -rf $V $V.work; $PY -m venv $V; F=$WHL; [ $ART = sdist ] && F=$SD
  PIP_NO_CACHE_DIR=1 $V/bin/pip install -q "$F" pytest jsonschema > $V.install.log 2>&1; irc=$?
  np=$($V/bin/python -c "import numpy;print(numpy.__version__)" 2>/dev/null); sp=$($V/bin/python -c "import scipy;print(scipy.__version__)" 2>/dev/null)
  vo=$(cd /tmp && $V/bin/kotha --version 2>&1)
  pt=$(cd $SRC && $V/bin/python -m pytest -q -p no:cacheprovider tests > $V.pytest.log 2>&1; tail -1 $V.pytest.log)
  bt=$(cd $C && $V/bin/python -m pytest -q -p no:cacheprovider webapp/tests/test_build.py 2>&1 | tail -1)
  W="$V.work/KOTHA 検証 S4"; mkdir -p "$W"; cd "$W"
  $V/bin/kotha run $SRC/examples/statins_job.json -o statins_result.json > run.log 2>&1; crc=$?
  $V/bin/kotha verify statins_result.json --job $SRC/examples/statins_job.json > verify.log 2>&1; vfrc=$?
  $V/bin/kotha report statins_result.json -o statins_report.html > report.log 2>&1; rrc=$?
  fr=""; for f in $S/forged/*.json; do $V/bin/kotha verify $f > forged_$(basename $f .json).log 2>&1; rc=$?; fr="$fr$(basename $f .json | cut -d_ -f1)=$rc "; done
  $V/bin/kotha verify $S/forged/F10_stagec_changed_consistent_rerun.json --job $SRC/examples/synthetic_credible_job.json > f10job.log 2>&1; f10=$?
  $V/bin/kotha verify nonexistent.json > missing.log 2>&1; mrc=$?
  echo "{bad" > bad.json; $V/bin/kotha validate bad.json > badjson.log 2>&1; brc=$?
  tb=$(cat missing.log badjson.log | grep -c Traceback)
  PYTHONIOENCODING=cp1252 $V/bin/kotha run $SRC/examples/statins_job.json -o "結果 統計.json" --report "報告 統計.html" > jp.log 2>&1; jrc=$?
  jf=$(ls "結果 統計.json" "報告 統計.html" 2>/dev/null | wc -l)
  printf '\xef\xbb\xbf' > bom.json; cat $SRC/examples/statins_job.json >> bom.json; $V/bin/kotha validate bom.json > bom.log 2>&1; bomrc=$?
  cmp=$(/usr/bin/python3 - "$W/statins_result.json" "$SRC/examples/statins_result.json" <<'PY'
import json,sys
a=json.load(open(sys.argv[1]))["results"]; b=json.load(open(sys.argv[2]))["results"]; m=[0.0]
def walk(x,y):
    if isinstance(x,dict): [walk(x[k],y[k]) for k in x]
    elif isinstance(x,list): [walk(p,q) for p,q in zip(x,y)]
    elif isinstance(x,float): m[0]=max(m[0],abs(x-y))
walk(a,b); print("%.3g"%m[0])
PY
)
  cd $S
  echo "$(basename $PY),$ART,$irc,$np,$sp,\"$vo\",\"$pt\",\"$bt\",$crc,$vfrc,$rrc,\"$fr\",$f10,$mrc,$brc,$tb,$jrc,$jf,$bomrc,$cmp" >> $M/matrix.csv
done; done; echo "matrix done" >> done.log
# C. browsers on the fresh-clone dist, with the regenerated forged/genuine imports
mkdir -p browser_out; cp -r <local> . 2>/dev/null
for b in chrome edge firefox webkit mobile_chromium_pixel7 mobile_webkit_iphone13; do
  DISPLAY=:0 HEADED=1 IMPORTS=$S/forged timeout 1800 <local> $T/browser_matrix.py $b $C/webapp/dist cases browser_out > browser_out/$b.stdout 2>&1; echo "$b rc=$?" >> done.log
done
<local> $T/compare.py <local> browser_out $C > numerical_s4.csv 2> compare.err; echo "compare rc=$?" >> done.log
<local> $C/kotha_pkg/tools/s3r_a11y/a11y_checks.py $C/webapp/dist a11y > a11y.log 2>&1; echo "a11y rc=$?" >> done.log
echo ALL_DONE >> done.log
