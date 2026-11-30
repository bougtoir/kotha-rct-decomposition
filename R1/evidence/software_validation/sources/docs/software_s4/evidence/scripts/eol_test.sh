#!/usr/bin/env bash
# S4 line-ending checkout test (Linux git simulating core.autocrlf; NOT native Windows)
set -u
SRC=<local>; W=<local>; rm -rf $W; mkdir -p $W
E=7b7d07f4bf6e29833ea869e82db5141258a8408682aa2f3ddd1e6059a8a2e7ef; L=291aca4a0d47deeaa82304d80fa8e13103315097b8aac958cb1de12a50edcdf0
git --version
for rev in 1bbb8c3c4 d36af1b70; do for ac in true false; do
  d=$W/${rev}_autocrlf_$ac
  git -c core.autocrlf=$ac clone -q --no-checkout --filter=blob:none "file://$SRC" $d 2>/dev/null || git clone -q --no-checkout "file://$SRC" $d
  git -C $d config core.autocrlf $ac
  git -C $d sparse-checkout set --no-cone /rct-decomposition/R1/ >/dev/null
  git -C $d checkout -q $rev
  R=$d/rct-decomposition/R1
  e1=$(sha256sum < $R/code/kotha_borrow.py | cut -c1-64); e2=$(sha256sum < $R/kotha_pkg/src/kotha/_engine/kotha_borrow.py | cut -c1-64)
  led=$(ls $R/results/*.json | head -1); 
  ln=$(python3 -c "import json,sys;print(len(json.load(open(sys.argv[1]))))" $R/results/numerical_ledger_R1.json 2>/dev/null)
  l1=$(sha256sum < $R/results/numerical_ledger_R1.json | cut -c1-64)
  crlf=$(grep -c $'\r' $R/code/kotha_borrow.py)
  echo "rev=$rev autocrlf=$ac engine_code=$([ $e1 = $E ] && echo OK || echo DRIFT:${e1:0:12}) engine_pkg=$([ $e2 = $E ] && echo OK || echo DRIFT:${e2:0:12}) ledger=$([ $l1 = $L ] && echo OK || echo DRIFT:${l1:0:12}) ledger_n=$ln crlf_lines_engine=$crlf"
done; done
