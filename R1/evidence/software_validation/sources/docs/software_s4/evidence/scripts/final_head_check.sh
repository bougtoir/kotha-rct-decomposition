#!/usr/bin/env bash
# S4 final-HEAD fresh-clone check (Linux git simulating core.autocrlf; NOT native Windows)
set -u
REV=${1:?rev}; SRC=<local>; W=<local>; mkdir -p $W
E=7b7d07f4bf6e29833ea869e82db5141258a8408682aa2f3ddd1e6059a8a2e7ef; L=291aca4a0d47deeaa82304d80fa8e13103315097b8aac958cb1de12a50edcdf0
for ac in true false; do
  d=$W/${REV}_autocrlf_$ac; rm -rf $d
  git -c core.autocrlf=$ac clone -q --no-checkout "file://$SRC" $d
  git -C $d config core.autocrlf $ac
  git -C $d sparse-checkout set --no-cone /rct-decomposition/R1/ >/dev/null
  git -C $d checkout -q $REV
  R=$d/rct-decomposition/R1
  e1=$(sha256sum < $R/code/kotha_borrow.py | cut -c1-64); e2=$(sha256sum < $R/kotha_pkg/src/kotha/_engine/kotha_borrow.py | cut -c1-64); l1=$(sha256sum < $R/results/numerical_ledger_R1.json | cut -c1-64)
  crlf_tools=$(cd $R && grep -l $'\r' $(git ls-files 'kotha_pkg/tools/**/*.sh' 'kotha_pkg/tools/**/*.py' 'kotha_pkg/tools/*.sh' 'kotha_pkg/tools/**/*.R' 'kotha_pkg/tools/**/*.json' 'webapp/tests/*') 2>/dev/null | wc -l)
  echo "rev=$(git -C $d rev-parse HEAD) autocrlf=$ac engine_code=$([ $e1 = $E ] && echo OK || echo DRIFT) engine_pkg=$([ $e2 = $E ] && echo OK || echo DRIFT) ledger=$([ $l1 = $L ] && echo OK || echo DRIFT) cmp_ledger=$(cmp -s $R/results/numerical_ledger_R1.json $SRC/rct-decomposition/R1/results/numerical_ledger_R1.json && echo identical || echo DIFFER) crlf_tool_or_test_files=$crlf_tools"
  python3 - $R <<'P'
import csv,glob,hashlib,os,sys
R=sys.argv[1]; ok=bad=miss=0; bads=[]
for led in sorted(glob.glob(R+'/data/raw/**/ACQUISITION_LEDGER*.csv',recursive=True)):
    rows=list(csv.DictReader(open(led,encoding='utf-8-sig',newline='')))
    if not rows: continue
    pk=next((k for k in rows[0] if k and ('path' in k.lower() or 'file' in k.lower())),None); hk=next((k for k in rows[0] if k and 'sha256' in k.lower()),None)
    if not pk or not hk: continue
    for r in rows:
        p=(r[pk] or '').strip(); h=(r[hk] or '').strip().lower()
        if not p or len(h)!=64: continue
        cands=[os.path.join(R,p),os.path.join(os.path.dirname(led),p),os.path.join(R,'..',p),os.path.join(R,'data','raw',p)]
        f=next((c for c in cands if os.path.isfile(c)),None)
        if f is None: miss+=1; continue
        if hashlib.sha256(open(f,'rb').read()).hexdigest()==h: ok+=1
        else: bad+=1; bads.append(os.path.relpath(f,R))
print(f"  raw-ledger sha256: match={ok} mismatch={bad} not_in_checkout={miss} {bads[:8]}")
P
done
d=$W/${REV}_autocrlf_true/rct-decomposition/R1
(cd $d/kotha_pkg && bash tools/package_audit.sh > $W/package_audit_autocrlf_true.log 2>&1; echo "package_audit rc=$?")
