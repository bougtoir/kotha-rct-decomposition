#!/usr/bin/env python3
"""Gate 3I software evaluation ledger, separate from the frozen 869-entry scientific ledger.
Every value is read from a persisted evidence file (S3-R burden benchmark, S5 numerical comparison table,
DataCite record of the archived release); nothing is typed in. Writes results/software_evaluation_ledger_R1.json."""
import csv, json, os, hashlib, collections
R1 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda *p: os.path.join(R1, *p)
SRC = dict(burden='docs/software_s3_repair/KOTHA_S3R_BURDEN_BENCHMARK.csv',
           numerical='docs/software_s5/evidence/numerical_s5.csv',
           release='data/raw/datacite/onishi2026kotha.json')
EVID = J('evidence', 'software_validation', 'sources')


def P(k):
    # In the public mirror the docs/software_* originals are byte-identical copies under evidence/software_validation/sources/.
    p = J(SRC[k])
    return p if os.path.isfile(p) else os.path.join(EVID, SRC[k])


sha = {k: hashlib.sha256(open(P(k), 'rb').read()).hexdigest() for k in SRC}
L = {}


def put(key, value, unit, src, note, text=None):
    L[key] = dict(value=value, text=text if text is not None else (f'{value:,}' if isinstance(value, int) else str(value)),
                  unit=unit, source=f'{SRC[src]} (SHA-256 {sha[src][:16]})', note=note)


rows = [r for r in csv.DictReader(open(P('burden'))) if r['phase'] == 'repeat_use']
B = {r['workflow']: r for r in rows}
names = dict(W1='existing R packages, native functions only', W2='validator-written R script, all outputs',
             W3='KOTHA in the browser', W4='KOTHA command line', W5='browser, local run and re-import')
for w, r in B.items():
    put(f'swb_{w.lower()}_lines', int(r['code_lines_written']), 'lines of analysis code (non-blank, non-comment)', 'burden', names[w])
    put(f'swb_{w.lower()}_fields', int(r['user_entered_fields']), 'user-entered fields', 'burden', names[w])
    put(f'swb_{w.lower()}_outputs', int(r['outputs_produced']), 'of the prespecified outputs', 'burden', names[w])
setup = {r['workflow']: int(r['commands']) for r in csv.DictReader(open(P('burden'))) if r['phase'] == 'initial_setup'}
for w, n in setup.items():
    put(f'swb_{w.lower()}_setup', n, 'initial setup steps', 'burden', names[w])
put('swb_n_outputs', max(int(r['outputs_produced']) for r in rows), 'prespecified outputs O1-O15', 'burden', 'protocol output set (O1-O15); W2-W5 produce all of them')

N = list(csv.DictReader(open(P('numerical'))))
put('swn_total', len(N), 'comparisons', 'numerical', 'all prespecified comparisons, Linux, S5 staged tree')
put('swn_fail', sum(r['verdict'] == 'FAIL' for r in N), 'comparisons outside tolerance', 'numerical', 'retained, not masked')
put('swn_cases', len({r['case'] for r in N}), 'cases', 'numerical', 'two clinical examples, two synthetic cases, seven edge cases')
grp = collections.defaultdict(collections.Counter)
for r in N:
    c = r['comparison']
    g = 'web' if c.startswith('web[') else c
    grp[g][r['verdict']] += 1
for g, key in [('pkg_vs_REF-H401', 'h401'), ('pkg_vs_REF-Hquad', 'hquad'), ('pkg_vs_REF-metafor', 'metafor'),
               ('pkg_vs_REF-BM', 'bm'), ('engine_tau0_vs_REF-RB', 'rb'), ('web', 'web')]:
    put(f'swn_{key}_n', sum(grp[g].values()), 'comparisons', 'numerical', g)
    put(f'swn_{key}_fail', grp[g]['FAIL'], 'comparisons outside tolerance', 'numerical', g)
put('swn_web_profiles', len({r['comparison'].split(']')[0] for r in N if r['comparison'].startswith('web[')}), 'browser profiles',
    'numerical', 'Chrome, Edge, Firefox, WebKit and two emulated mobile profiles, all on Linux')
hq = [r for r in N if r['comparison'] == 'pkg_vs_REF-Hquad' and r['verdict'] == 'FAIL']
put('swn_hquad_fail_cases', ', '.join(sorted({r['case'] for r in hq})), 'case', 'numerical', 'cases of the adaptive-quadrature FAIL rows')

a = json.load(open(P('release')))['data']['attributes']
put('sw_release_version', a['version'], 'version', 'release', 'archived release')
json.dump(L, open(J('results', 'software_evaluation_ledger_R1.json'), 'w'), indent=1, ensure_ascii=False)
print(len(L), 'entries'); print({k: v['text'] for k, v in L.items()})
