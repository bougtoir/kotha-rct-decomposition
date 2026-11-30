#!/bin/bash
# S5 Linux QC on the staged standalone tree (<local>); NOT native Windows/macOS
set -u
S=<local>; C=<local>; WIP=<local>; T=$WIP/kotha_pkg/tools/s3_independent
SRC=$C/kotha_pkg; rm -rf $S; mkdir -p $S; cd $S; : > done.log
echo "stage_head=$(git -C $C rev-parse HEAD) tracked_changes=$(git -C $C status --porcelain --untracked-files=no | wc -l)" >> done.log
V0=<local>
$V0/bin/python $T/forge_results.py $SRC/examples/synthetic_not_credible_result.json forged > forge.log 2>&1
$V0/bin/python $T/forge_results_s3r.py $SRC/examples forged >> forge.log 2>&1; echo "forge rc=$?" >> done.log
echo "env,forged_rcs_no_job,F10_with_job_rc,missing_file_rc,bad_json_rc,traceback_seen,jp_cp1252_run_rc,jp_cp1252_files,bom_validate_rc,report_rc" > cli.csv
for V in <local>; do V=${V%/}; W="$S/work/$(basename $V)/KOTHA 検証 S5"; mkdir -p "$W"; cd "$W"
  fr=""; for f in $S/forged/*.json; do $V/bin/kotha verify $f > forged_$(basename $f .json).log 2>&1; rc=$?; fr="$fr$(basename $f .json | cut -d_ -f1)=$rc "; done
  $V/bin/kotha verify $S/forged/F10_stagec_changed_consistent_rerun.json --job $SRC/examples/synthetic_credible_job.json > f10job.log 2>&1; f10=$?
  $V/bin/kotha verify nonexistent.json > missing.log 2>&1; mrc=$?
  echo "{bad" > bad.json; $V/bin/kotha validate bad.json > badjson.log 2>&1; brc=$?
  tb=$(cat missing.log badjson.log | grep -c Traceback)
  PYTHONIOENCODING=cp1252 $V/bin/kotha run $SRC/examples/statins_job.json -o "結果 統計.json" --report "報告 統計.html" > jp.log 2>&1; jrc=$?
  jf=$(ls "結果 統計.json" "報告 統計.html" 2>/dev/null | wc -l)
  printf '\xef\xbb\xbf' > bom.json; cat $SRC/examples/statins_job.json >> bom.json; $V/bin/kotha validate bom.json > bom.log 2>&1; bomrc=$?
  $V/bin/kotha report "結果 統計.json" -o r.html > rep.log 2>&1; rrc=$?
  cd $S; echo "$(basename $V),\"$fr\",$f10,$mrc,$brc,$tb,$jrc,$jf,$bomrc,$rrc" >> cli.csv
done; echo "cli done" >> done.log
mkdir -p browser_out; cp -r <local> .
for b in chrome edge firefox webkit mobile_chromium_pixel7 mobile_webkit_iphone13; do
  DISPLAY=:0 HEADED=1 IMPORTS=$S/forged timeout 1800 <local> $T/browser_matrix.py $b $C/webapp/dist cases browser_out > browser_out/$b.stdout 2>&1; echo "$b rc=$?" >> done.log
done
<local> $T/compare.py <local> browser_out $WIP > numerical_s5.csv 2> compare.err; echo "compare rc=$?" >> done.log
<local> $WIP/kotha_pkg/tools/s3r_a11y/a11y_checks.py $C/webapp/dist a11y > a11y.log 2>&1; echo "a11y rc=$?" >> done.log
echo ALL_DONE >> done.log
