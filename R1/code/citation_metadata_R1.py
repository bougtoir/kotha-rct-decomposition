#!/usr/bin/env python3
"""Citation metadata audit: every DOI in manuscript/reference_keys_R1.csv must resolve in Crossref
(persisted JSON in data/raw/crossref/). Writes manuscript/citation_metadata_R1.csv."""
import csv, json, os
B = os.path.join(os.path.dirname(__file__), '..')
out = []
for r in csv.DictReader(open(os.path.join(B, 'manuscript', 'reference_keys_R1.csv'))):
    f = os.path.join(B, 'data', 'raw', 'crossref', r['key'] + '.json')
    dc = os.path.join(B, 'data', 'raw', 'datacite', r['key'] + '.json')
    if os.path.exists(dc):  # software DOI registered with DataCite (Zenodo), not Crossref
        a = json.load(open(dc))['data']['attributes']
        out.append({**r, 'resolved': a['doi'].lower() == r['doi'].lower(), 'first_author': a['creators'][0]['familyName'],
                    'year': a['publicationYear'], 'journal': a['publisher'], 'volume': '', 'issue': '', 'pages': '',
                    'title': a['titles'][0]['title'], 'n_authors': len(a['creators'])}); continue
    if not os.path.exists(f):
        out.append({**r, 'resolved': False}); continue
    m = json.load(open(f))['message']
    au = m.get('author', [{}])
    first = au[0].get('family', au[0].get('name', '')) if au else ''
    yr = (m.get('issued', {}).get('date-parts') or [[None]])[0][0]
    out.append({**r, 'resolved': m['DOI'].lower() == r['doi'].lower(), 'first_author': first, 'year': yr,
                'journal': (m.get('container-title') or [''])[0], 'volume': m.get('volume', ''),
                'issue': m.get('issue', ''), 'pages': m.get('page', ''), 'title': (m.get('title') or [''])[0],
                'n_authors': len(au)})
with open(os.path.join(B, 'manuscript', 'citation_metadata_R1.csv'), 'w', newline='') as fh:
    keys = list(dict.fromkeys(k for o in out for k in o))
    w = csv.DictWriter(fh, fieldnames=keys); w.writeheader(); w.writerows(out)
print(sum(o['resolved'] for o in out), '/', len(out), 'DOIs resolved')
