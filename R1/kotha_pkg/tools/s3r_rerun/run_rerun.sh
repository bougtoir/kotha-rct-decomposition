#!/bin/bash
# S3-R Linux rerun of the independent numerical references and browser matrix on the clean clone (clean2)
R=/home/ubuntu/s3r/rerun; C=/home/ubuntu/s3r/clean2/rct-decomposition/R1; T=$C/kotha_pkg/tools/s3_independent; V=$R/venv-eval
cd $R
while ! grep -q "^rc=" /home/ubuntu/s3r/burden/measure.log; do sleep 15; done   # do not overlap with burden timing
rm -rf $V; python3.10 -m venv $V && $V/bin/pip -q install $C/kotha_pkg/dist/kotha-0.1.0-py3-none-any.whl
for f in cases/*_job.json; do n=$(basename $f _job.json)
  $V/bin/kotha validate $f > s3out/$n.validate.txt 2>&1
  $V/bin/kotha run $f --output s3out/${n}_pkg_result.json > s3out/$n.run.txt 2>&1
  $V/bin/kotha verify s3out/${n}_pkg_result.json --job $f > s3out/$n.verify.txt 2>&1; echo "$n verify rc=$?" >> pkg_done.log
  $V/bin/python $T/engine_tau0.py $f s3out/${n}_pkg_result.json s3out/${n}_engine_tau0.json
done
for f in cases/*_job.json; do n=$(basename $f _job.json); for m in trap401 quad; do echo "$f $m $R/s3out/${n}_ref_$m.json"; done; done > refs_todo.txt
cat refs_todo.txt | xargs -P3 -L1 sh -c 'start=$(date +%s); '$V'/bin/python '$T'/ref_hand.py "$0" "$1" "$2" > "$2.log" 2>&1; echo "$(basename $2) rc=$? s=$(( $(date +%s)-start ))"' > refs_done.log 2>&1
for f in cases/*_job.json; do n=$(basename $f _job.json); s=$(date +%s); Rscript $T/ref_r.R $f s3out/${n}_ref_R.json > s3out/${n}_ref_R.log 2>&1; echo "$n rc=$? s=$(( $(date +%s)-s ))" >> r_done.log; done
for b in chrome edge firefox webkit mobile_chromium_pixel7 mobile_webkit_iphone13; do
  DISPLAY=:0 HEADED=1 IMPORTS=/home/ubuntu/s3r/imports timeout 1800 /home/ubuntu/s3r/venv-burden/bin/python $T/browser_matrix.py $b $C/webapp/dist cases browser_out > browser_out/$b.stdout 2>&1; echo "$b rc=$?" >> browser_done.log
done
$V/bin/python $T/compare.py s3out browser_out $C > numerical_rerun.csv 2> compare.err; echo "compare rc=$?" >> browser_done.log
echo RERUN_ALL_DONE >> browser_done.log
