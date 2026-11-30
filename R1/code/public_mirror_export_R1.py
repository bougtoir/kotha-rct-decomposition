#!/usr/bin/env python3
"""Gate 3K: export the audited R1 tree into the public research mirror's R1/ directory (sync branch worktree).
Usage: python3 code/public_mirror_export_R1.py <target_R1_dir>
Allowlist = committed R1 files minus the deny rules below, plus evidence/software_validation/ (built by public_evidence_R1.py).
Writes PUBLIC_MIRROR_MANIFEST.csv (path, bytes, SHA-256) and lists removed stale files in PUBLIC_MIRROR_REMOVED.txt."""
import csv, hashlib, os, re, shutil, subprocess, sys
R1 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DST = os.path.abspath(sys.argv[1])
DENY = [re.compile(x) for x in (r'^data/raw/pubmed/pmid_[0-9]+\.txt$', r'^data/raw/(journal|fulltext_private)/', r'^docs/software_s[0-9a-z_]+/', r'^data/raw/software_s[0-9a-z]+/')]
KEEP_MIRROR_ONLY = {'PUBLIC_MIRROR_NOTE.md'}
tracked = [f for f in subprocess.run(['git', '-c', 'core.quotepath=off', 'ls-files', '-z'], cwd=R1, capture_output=True, text=True, check=True).stdout.split('\0') if f]
files = sorted(f for f in tracked if not any(d.search(f) for d in DENY) and f not in KEEP_MIRROR_ONLY)
ev = os.path.join(R1, 'evidence', 'software_validation')
files += sorted(os.path.relpath(os.path.join(d, n), R1) for d, _, ns in os.walk(ev) for n in ns)
assert not [f for f in files if re.search(r'(^|/)(journal|fulltext_private)/|pubmed/pmid_', f) and not f.startswith('evidence/')], 'denied path in allowlist'
old = sorted(os.path.relpath(os.path.join(d, n), DST) for d, _, ns in os.walk(DST) for n in ns)
removed = [f for f in old if f not in set(files) and f not in KEEP_MIRROR_ONLY and not f.startswith('PUBLIC_MIRROR_')]
for f in removed: os.remove(os.path.join(DST, f))
rows = []
for f in files:
    d = os.path.join(DST, f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copyfile(os.path.join(R1, f), d)
    b = open(d, 'rb').read(); rows.append((f, len(b), hashlib.sha256(b).hexdigest()))
with open(os.path.join(DST, 'PUBLIC_MIRROR_MANIFEST.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['path', 'bytes', 'sha256']); w.writerows(rows)
open(os.path.join(DST, 'PUBLIC_MIRROR_REMOVED.txt'), 'w').write(''.join(f + '\n' for f in removed))
for d, ds, ns in sorted(os.walk(DST), reverse=True):
    if not ds and not ns: os.rmdir(d)
print(len(files), 'files exported;', len(removed), 'stale files removed')
