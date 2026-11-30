#!/usr/bin/env python3
"""Gate 3K: build the public software-validation evidence bundle evidence/software_validation/ from committed sources.
Allowlist only; local machine paths in text files are masked as <local>; every output file is listed in MANIFEST.csv
(with source path, source SHA-256 and whether it was masked) and SHA256SUMS. FAIL rows are extracted mechanically."""
import csv, hashlib, os, re, shutil, subprocess
R1 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(R1, 'evidence', 'software_validation')
ALLOW_DIRS = ['docs/software_s1', 'docs/software_s2', 'docs/software_s3', 'docs/software_s3_repair', 'docs/software_s3_windows',
              'docs/software_s4', 'docs/software_s5', 'docs/software_s5l', 'docs/software_s5p',
              'data/raw/software_s1', 'data/raw/software_s2', 'data/raw/software_s4', 'data/raw/software_s5', 'data/raw/software_s5l']
ALLOW_FILES = ['code/software_ledger_R1.py', 'code/public_evidence_R1.py', 'results/software_evaluation_ledger_R1.json',
               'data/raw/datacite/onishi2026kotha.json', 'data/raw/ACQUISITION_LEDGER_S5P.csv']
DENY = re.compile(r'(^|/)(private|fulltext_private|pubmed|journal)(/|$)|\.(pem|key|env)$')
TEXT = {'.md', '.txt', '.csv', '.json', '.log', '.py', '.sh', '.R', '.yml', '.yaml', '.html', '.patch', '.diff', '.tsv', '.cff', '.toml'}
MASK = [(re.compile(r'/home/ubuntu(/[^\s"\'`<>)|,;]*)?'), '<local>'), (re.compile(r'C:\\Users\\[^\s"\'`<>|,;]+'), '<local-win>')]
if not os.path.isdir(os.path.join(R1, 'docs', 'software_s5')):
    # Public mirror: originals are not present; verify the shipped copies and regenerate the derived tables in memory.
    sums = [l.split('  ', 1) for l in open(os.path.join(OUT, 'SHA256SUMS')).read().splitlines()]
    bad = [p for h, p in sums if hashlib.sha256(open(os.path.join(OUT, p), 'rb').read()).hexdigest() != h]
    num = list(csv.DictReader(open(os.path.join(OUT, 'sources/docs/software_s5/evidence/numerical_s5.csv'))))
    fails = [r for r in num if r['verdict'] == 'FAIL']
    shipped = list(csv.DictReader(open(os.path.join(OUT, 'NUMERICAL_FAIL_ROWS.csv'))))
    ok = not bad and shipped == fails
    print('CHECK', 'PASS' if ok else 'FAIL', len(sums), 'files;', len(num), 'comparisons;', len(fails), 'FAIL rows;', 'mismatched:', bad)
    raise SystemExit(0 if ok else 1)
tracked = subprocess.run(['git', 'ls-files'], cwd=R1, capture_output=True, text=True, check=True).stdout.split('\n')
src = sorted(f for f in tracked if f and (f in ALLOW_FILES or any(f.startswith(d + '/') for d in ALLOW_DIRS)) and not DENY.search(f))
if os.path.isdir(OUT): shutil.rmtree(OUT)
rows = []
for f in src:
    dst = os.path.join(OUT, 'sources', f); os.makedirs(os.path.dirname(dst), exist_ok=True)
    b = open(os.path.join(R1, f), 'rb').read(); masked = False
    if os.path.splitext(f)[1] in TEXT:
        t = b.decode('utf-8', errors='surrogateescape'); t2 = t
        for rx, rep in MASK: t2 = rx.sub(rep, t2)
        if t2 != t: masked = True; b2 = t2.encode('utf-8', errors='surrogateescape')
        else: b2 = b
    else: b2 = b
    open(dst, 'wb').write(b2)
    rows.append(dict(path='sources/' + f, bytes=len(b2), sha256=hashlib.sha256(b2).hexdigest(), source='rct-decomposition/R1/' + f,
                     source_sha256=hashlib.sha256(b).hexdigest(), masked_local_paths=masked))
num = list(csv.DictReader(open(os.path.join(R1, 'docs/software_s5/evidence/numerical_s5.csv'))))
fails = [r for r in num if r['verdict'] == 'FAIL']
with open(os.path.join(OUT, 'NUMERICAL_FAIL_ROWS.csv'), 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(num[0])); w.writeheader(); w.writerows(fails)
with open(os.path.join(OUT, 'NUMERICAL_SUMMARY.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['comparison', 'PASS', 'FAIL'])
    for c in sorted({r['comparison'] for r in num}):
        w.writerow([c, sum(r['comparison'] == c and r['verdict'] == 'PASS' for r in num), sum(r['comparison'] == c and r['verdict'] == 'FAIL' for r in num)])
    w.writerow(['TOTAL', sum(r['verdict'] == 'PASS' for r in num), len(fails)])
for n in ['NUMERICAL_FAIL_ROWS.csv', 'NUMERICAL_SUMMARY.csv']:
    b = open(os.path.join(OUT, n), 'rb').read()
    rows.append(dict(path=n, bytes=len(b), sha256=hashlib.sha256(b).hexdigest(), source='generated from docs/software_s5/evidence/numerical_s5.csv',
                     source_sha256='', masked_local_paths=False))
win = list(csv.DictReader(open(os.path.join(R1, 'docs/software_s3_windows/KOTHA_S3W_PLATFORM_MATRIX.csv'))))
wc = {v: sum(r['verdict'] == v for r in win) for v in ('PASS', 'FAIL', 'UNTESTED')}
fby = {}
for r in fails: fby[r['comparison']] = fby.get(r['comparison'], 0) + 1
src_commit = subprocess.run(['git', 'log', '-1', '--format=%H', '--'] + ALLOW_DIRS + ALLOW_FILES, cwd=R1, capture_output=True, text=True, check=True).stdout.strip()
readme = open(os.path.join(R1, 'docs/gate3k/EVIDENCE_README_TEMPLATE.md')).read().format(
    SRC_COMMIT=src_commit, ALLOW=', '.join(f'`{d}/`' for d in ALLOW_DIRS) + ', ' + ', '.join(f'`{f}`' for f in ALLOW_FILES), DENY='`' + DENY.pattern + '`',
    N=len(num), PASS=len(num) - len(fails), FAIL=len(fails), NSRC=len(src), NMASK=sum(r['masked_local_paths'] for r in rows),
    FAILBY='; '.join(f'{k}: {v}' for k, v in sorted(fby.items())), WPASS=wc['PASS'], WFAIL=wc['FAIL'], WUNT=wc['UNTESTED'], WN=len(win))
open(os.path.join(OUT, 'README.md'), 'w').write(readme)
b = readme.encode()
rows.append(dict(path='README.md', bytes=len(b), sha256=hashlib.sha256(b).hexdigest(), source='generated from docs/gate3k/EVIDENCE_README_TEMPLATE.md',
                 source_sha256='', masked_local_paths=False))
with open(os.path.join(OUT, 'MANIFEST.csv'), 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
with open(os.path.join(OUT, 'SHA256SUMS'), 'w') as fh:
    for r in rows: fh.write(f"{r['sha256']}  {r['path']}\n")
print(len(src), 'source files;', sum(r['masked_local_paths'] for r in rows), 'masked;', len(num), 'comparisons;', len(fails), 'FAIL')
