#!/bin/bash
# S3-R browser/a11y rerun on a fresh clone after the report-preview CSP fix (commit given as $1)
set -u; R3=/home/ubuntu/s3r/rerun5; R=/home/ubuntu/s3r/rerun; cd $R3
rm -rf clean5; git clone -q /home/ubuntu/repos/wip clean5 && git -C clean5 checkout -q $1 && echo "clone rc=$? head=$(git -C clean5 rev-parse HEAD)" > done.log
C=$R3/clean5/rct-decomposition/R1; T=$C/kotha_pkg/tools/s3_independent
(cd $C && /home/ubuntu/s3r/venv-build/bin/python webapp/build.py --fetch-runtime) > build.log 2>&1; echo "build rc=$?" >> done.log
sha256sum $C/kotha_pkg/src/kotha/_engine/kotha_borrow.py $C/results/numerical_ledger_R1.json >> done.log 2>&1
mkdir -p browser_out; cp $R/cases -r . 2>/dev/null
for b in chrome edge firefox webkit mobile_chromium_pixel7 mobile_webkit_iphone13; do
  DISPLAY=:0 HEADED=1 IMPORTS=/home/ubuntu/s3r/imports timeout 1800 /home/ubuntu/s3r/venv-burden/bin/python $T/browser_matrix.py $b $C/webapp/dist cases browser_out > browser_out/$b.stdout 2>&1; echo "$b rc=$?" >> done.log
done
$R/venv-eval/bin/python $T/compare.py $R/s3out browser_out $C > numerical_rerun5.csv 2> compare.err; echo "compare rc=$?" >> done.log
/home/ubuntu/s3r/venv-burden/bin/python $C/kotha_pkg/tools/s3r_a11y/a11y_checks.py $C/webapp/dist a11y > a11y.log 2>&1; echo "a11y rc=$?" >> done.log
echo ALL_DONE >> done.log
