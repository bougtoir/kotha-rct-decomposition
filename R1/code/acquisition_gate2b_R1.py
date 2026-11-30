#!/usr/bin/env python3
"""Gate 2B acquisition ledger for raw files added after the Gate 2A SHA256SUMS manifest (journal instructions,
Crossref metadata). The Gate 2A manifest (data/raw/SHA256SUMS) is left unchanged; Gate 2B files get their own
manifest (data/raw/SHA256SUMS_GATE2B) and ledger (data/raw/ACQUISITION_LEDGER_GATE2B.csv)."""
import csv, hashlib, os
R = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw')
SRC = {
    'journal/jbs_ifa_wayback_20220618.html': ('http://web.archive.org/web/20220618131204/http://www.tandfonline.com/action/authorSubmission?show=instructions&journalCode=lbps20',
                                              'Internet Archive snapshot of JBS Instructions for Authors (2022-06-18); current page blocked by Cloudflare HTTP 403 on 2026-11-22'),
    'journal/jbs_ifa_wayback_20220618.txt': ('derived text of jbs_ifa_wayback_20220618.html', 'text extraction of the archived page'),
    'journal/tf_manuscript_layout_guide.html': ('https://authorservices.taylorandfrancis.com/publishing-your-research/making-your-submission/formatting-and-templates/', 'Taylor & Francis Author Services layout guide'),
    'journal/tf_manuscript_layout_guide.txt': ('derived text of tf_manuscript_layout_guide.html', 'text extraction'),
    'journal/tf_USChicagoB.pdf': ('Taylor & Francis reference style guide (Chicago B) PDF from Author Services', 'reference style guide'),
}
rows, sums = [], []
for d in ('journal', 'crossref'):
    for f in sorted(os.listdir(os.path.join(R, d))):
        rel = f'{d}/{f}'
        b = open(os.path.join(R, rel), 'rb').read()
        h = hashlib.sha256(b).hexdigest()
        if d == 'crossref':
            url, cond = f'https://api.crossref.org/works/<DOI for key {f[:-5]} in manuscript/reference_keys_R1.csv>', 'Crossref REST API metadata (CC0)'
        else:
            url, cond = SRC.get(rel, ('unknown', ''))
        rows.append({'file': rel, 'source_url': url, 'retrieved_utc': '2026-11-21/22 (Gate 2B)', 'bytes': len(b), 'sha256': h, 'licence_or_note': cond})
        sums.append(f'{h}  {rel}\n')
with open(os.path.join(R, 'ACQUISITION_LEDGER_GATE2B.csv'), 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
open(os.path.join(R, 'SHA256SUMS_GATE2B'), 'w').writelines(sums)
print(len(rows), 'files ledgered')
