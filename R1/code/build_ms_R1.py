#!/usr/bin/env python3
"""Build the R1 manuscript package (Gate 2B) from manuscript/src/*.md, results/numerical_ledger_R1.json,
tables/*.csv, persisted Crossref records and manuscript/figures/*.png.
Numbers are never typed into the text: every {{key}} is resolved from the ledger (or from data/*.csv below).
Citations [@key] are rendered author-date (Taylor & Francis Chicago B, as required by the journal's
instructions); equations are written in TeX and converted by pandoc to native Word OMML."""
import os, re, json, sys, subprocess, shutil
import pandas as pd, numpy as np
import pypandoc
from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_LINE_SPACING, WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

R1 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda *p: os.path.join(R1, *p)
SRC, OUT, FIGD = J('manuscript', 'src'), J('manuscript', 'out'), J('manuscript', 'figures')
os.makedirs(OUT, exist_ok=True)
DATA_URL = 'https://github.com/bougtoir/kotha-rct-decomposition'
# Release tag to be created on the public mirror commit that contains this revision; QC (Gate 3K) checks that it exists
# (persisted API record data/raw/github/kotha-rct-decomposition_tag.json) before the documents are treated as final.
DATA_TAG = 'r1-reproduction-v1'
SW_URLS = dict(sw_repo='https://github.com/bougtoir/kotha', sw_pypi='https://pypi.org/project/kotha/',
               sw_web='https://bougtoir.github.io/kotha/')

# ---------------- numbers ----------------
L = json.load(open(J('results', 'numerical_ledger_R1.json')))
V = {k: v['text'] for k, v in L.items()}
rct = pd.read_csv(J('data', 'statins_rct_R1.csv')).set_index('source_id')
for tag, sid in [('corona', 'CORONA 2007'), ('gissi', 'GISSI-HF 2008')]:
    V[f'{tag}_d1'] = f"{int(rct.loc[sid, 'deaths_trt']):,}"; V[f'{tag}_d0'] = f"{int(rct.loc[sid, 'deaths_ctl']):,}"
V['st_tip975_w'] = f"{round(100 * L['st_tip975']['value']):d}"
for s in ['valid', 'invalid']:
    V[f'k_main_kp_{s}_pborrow_pct'] = f"{100 * L[f'k_main_kp_{s}_pborrow']['value']:.0f}"
V['data_url'] = DATA_URL
V['data_tag'] = DATA_TAG
_sw = json.load(open(J('data', 'raw', 'datacite', 'onishi2026kotha.json')))['data']['attributes']
V.update(SW_URLS, sw_version=_sw['version'], sw_doi=_sw['doi'],
         sw_concept_doi=next(r['relatedIdentifier'] for r in _sw['relatedIdentifiers'] if r['relationType'] == 'IsVersionOf'))
V['st_obs_redpct'] = f"{round(100 * (1 - L['st_obs_est']['value'])):d}"
SWL = json.load(open(J('results', 'software_evaluation_ledger_R1.json')))
assert not set(SWL) & set(V), 'software ledger keys collide'
V.update({k: v['text'] for k, v in SWL.items()})
DERIVED = {k: V[k] for k in V if k not in L and k not in SWL}


def fill(text):
    miss = sorted(set(re.findall(r'\{\{(\w+)\}\}', text)) - set(V) - {'REFERENCES', 'TABLES', 'SUPP_TABLES'})
    if miss: sys.exit(f'unresolved ledger keys: {miss}')
    return re.sub(r'\{\{(\w+)\}\}', lambda m: V.get(m.group(1), m.group(0)), text)

# ---------------- references (Chicago author-date) ----------------
OVR = {  # corrections to Crossref metadata, documented in KOTHA_JBS_R1_CITATION_AUDIT.md
    'ibrahim2000': dict(authors=[('Ibrahim', 'Joseph G.'), ('Chen', 'Ming-Hui')], why='Crossref lists Chen first; article byline is Ibrahim and Chen'),
    'shrank2011': dict(authors=[('Shrank', 'William H.'), ('Patrick', 'Amanda R.'), ('Brookhart', 'M. Alan')], why='Crossref splits family name as "Alan Brookhart"'),
    'isis41995': dict(authors=[('ISIS-4 Collaborative Group', None)], why='no author in Crossref; corporate author'),
    'magic2002': dict(authors=[('Magnesium in Coronaries (MAGIC) Trial Investigators', None)], why='Crossref lists only the writing-committee chair; corporate author'),
    'gissihf2008': dict(authors=[('GISSI-HF Investigators', None)], why='capitalisation of corporate author'),
    'li2007': dict(year=2007, issue='2', pages='CD002755', why='Crossref record carries the 2009 reissue volume; review published 2007, Issue 2'),
    'rothwell2005': dict(title='External Validity of Randomised Controlled Trials: \u2018To Whom Do the Results of This Trial Apply?\u2019',
                         why='nested quotation marks rendered as single quotes (Chicago)'),
    'anglemyer2014': dict(pages='MR000034', why='Cochrane article number'),
    'weber2021': dict(authors=[('Weber', 'Sebastian'), ('Li', 'Yue'), ('Seaman', 'John W., III'), ('Kakizume', 'Tomoyuki'), ('Schmidli', 'Heinz')], pages='1-32', why='Crossref stores the suffix III as family name; JSS article pages'),
    'rover2020': dict(title='Bayesian Random-Effects Meta-Analysis Using the bayesmeta R Package', pages='1-51',
                      why='Crossref title contains markup and no page range; pages from the JSS article page (data/raw/journal)'),
    'viechtbauer2010': dict(title='Conducting Meta-Analyses in R with the metafor Package', why='Crossref title contains markup'),
}


def meta(k):
    dc = J('data', 'raw', 'datacite', f'{k}.json')
    if os.path.exists(dc):  # software archived at Zenodo: DataCite record, not Crossref
        a = json.load(open(dc))['data']['attributes']
        return dict(key=k, authors=[(c['familyName'], c['givenName']) for c in a['creators']], year=a['publicationYear'],
                    title=a['titles'][0]['title'], journal=a['publisher'], volume='', issue='', pages='', doi=a['doi'],
                    software=True, version=a['version'])
    m = json.load(open(J('data', 'raw', 'crossref', f'{k}.json'))); m = m.get('message', m)
    o = OVR.get(k, {})
    au = o.get('authors') or [((a.get('family') or a.get('name')), a.get('given')) for a in m.get('author', [])]
    yr = o.get('year') or ((m.get('published-print') or m.get('issued'))['date-parts'][0][0])
    title = o.get('title') or re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', m['title'][0])).strip()
    pages = o.get('pages') or m.get('page') or m.get('article-number') or ''
    vol = str(m.get('volume', '')); iss = o.get('issue', m.get('issue', ''))
    if k == 'li2007': vol = ''
    return dict(key=k, authors=au, year=yr, title=title, journal=m['container-title'][0], volume=vol, issue=iss, pages=pages, doi=m['DOI'])


KEYS = pd.read_csv(J('manuscript', 'reference_keys_R1.csv')).key.tolist()
M = {k: meta(k) for k in KEYS}
# disambiguate identical author-year labels (2006a/2006b) not needed if none collide
def cite_label(k):
    a = M[k]['authors']; f = a[0][0]
    lab = f if len(a) == 1 else (f'{f} and {a[1][0]}' if len(a) == 2 else f'{f} et al.')
    return f"{lab} {M[k]['year']}"
labels = {k: cite_label(k) for k in KEYS}
dup = pd.Series(labels).duplicated(keep=False)
if dup.any(): sys.exit(f'ambiguous citation labels: {pd.Series(labels)[dup].to_dict()}')
CITED = []


def cites(text):
    def rep(m):
        ks = [x.strip().lstrip('@') for x in m.group(1).split(';')]
        for k in ks:
            if k not in M: sys.exit(f'unknown citation key {k}')
            if k not in CITED: CITED.append(k)
        return '(' + '; '.join(labels[k] for k in ks) + ')'
    return re.sub(r'\[(@[^\]]+)\]', rep, text)


def ref_entry(k):
    r = M[k]; a = r['authors']
    def nm(i, x):
        fam, giv = x
        if giv is None: return fam
        giv = ' '.join(t + '.' if re.fullmatch(r'[A-Z]', t) else t for t in giv.split())
        return f'{fam}, {giv}' if i == 0 else f'{giv} {fam}'
    if len(a) > 10: names = ', '.join(nm(i, x) for i, x in enumerate(a[:7])) + ', et al.'
    elif len(a) == 1: names = nm(0, a[0])
    else: names = ', '.join(nm(i, x) for i, x in enumerate(a[:-1])) + ', and ' + nm(len(a) - 1, a[-1])
    vi = r['volume'] + (f" ({r['issue']})" if r['issue'] else '')
    r['pages'] = re.sub(r'(?<=\d)-(?=\d)', '\u2013', r['pages'] or '')
    loc = f"{vi}: {r['pages']}" if vi and r['pages'] else (vi or r['pages'])
    t = r['title'].rstrip('.').rstrip()
    t = t if t.endswith(('?', '!', '?\u2019')) else t + '.'
    if r.get('software'):
        return f"{names.rstrip('.')}. {r['year']}. \u201c{t}\u201d Version {r['version']}. {r['journal']}. https://doi.org/{r['doi']}."
    return f"{names.rstrip('.')}. {r['year']}. \u201c{t}\u201d *{r['journal']}* {loc}. https://doi.org/{r['doi']}."


def references():
    return '\n\n'.join(ref_entry(k) for k in sorted(CITED, key=lambda k: (M[k]['authors'][0][0].lower(), M[k]['year'])))

# ---------------- tables ----------------
def md_table(df):
    df = df.astype(str)
    return '\n'.join(['| ' + ' | '.join(df.columns) + ' |', '|' + '|'.join(['---'] * df.shape[1]) + '|'] +
                     ['| ' + ' | '.join(r) + ' |' for r in df.values])


def f2(x): return f'{x:.2f}'
def f3(x): return f'{x:.3f}'


def table1():
    s = pd.read_csv(J('tables', 'TableR1_1a_statin_inputs.csv'))
    s['Estimate (95% CI)'] = s.apply(lambda r: f"HR {r.hr:.2f} ({r.hr_lo:.2f} to {r.hr_hi:.2f})" + (' [95.5% CI]' if abs(r.ci_level - 0.955) < 1e-9 else ''), axis=1)
    s['Use'] = s.primary_analysis.map({'yes': 'primary', 'no': 'sensitivity only'})
    a = s[['source_id', 'role', 'population', 'followup', 'n_total', 'deaths_total', 'Estimate (95% CI)', 'Use']]
    a.columns = ['Study', 'Design', 'Population', 'Follow-up', 'N', 'Deaths', 'Estimate (95% CI)', 'Use']
    a = a.replace({'Design': {'RCT': 'RCT', 'OBS': 'Cohort'}})
    m = pd.read_csv(J('tables', 'TableR1_2c_magnesium_sets.csv'))
    b = pd.DataFrame({'Evidence set': m.set, 'Trials': m.k, 'Deaths': m.events.map(lambda x: f'{x:,}'),
                      'Common-effect OR (95% CI)': m['FE OR (95% CI)'], 'Random-effects OR (95% CI)': m['DL OR (95% CI)'],
                      'I² (%)': m.I2.round(0).astype(int)})
    return ('Table 1. Evidence used in the two clinical examples.\n\n(A) Statins in chronic heart failure (all-cause death; hazard ratios as published)\n\n' + md_table(a.fillna('')) +
            '\n\n(B) Intravenous magnesium in suspected acute myocardial infarction (all-cause mortality; Li et al. 2007 dataset)\n\n' + md_table(b) +
            '\n\nAbbreviations: CI, confidence interval; HR, hazard ratio; OR, odds ratio; RCT, randomized controlled trial. Values verified against PubMed abstracts or the published dataset; see Supplementary Table S1 for verification status.')


METH = [('RCT-only (Bayesian RE)', 'RCT-only'), ('Fixed-alpha power prior (alpha=0.3)', 'Fixed power prior, α = 0.3'), ('Fixed-alpha power prior (alpha=1.0)', 'Full borrowing, α = 1'),
        ('Normalised power prior (alpha~U(0,1))', 'Normalized power prior'), ('Robust MAP (w_vague=0.5)', 'Robust MAP, w = 0.5'), ('Robust MAP (w_vague=0.2)', 'Robust MAP, w = 0.2'), ('Robust MAP (w_vague=0.8)', 'Robust MAP, w = 0.8')]


def table2():
    rows = []
    for case, f in [('Statins (HR)', 'statins'), ('Magnesium (OR)', 'magnesium')]:
        t = pd.read_csv(J('results', f'{f}_borrowing_methods_R1.csv'))
        for key, lab in METH:
            r = {'Example': case, 'Analysis': lab}
            for model, cl in [('random-effects HN(0.5)', 'Random-effects RCT model'), ('common-effect', 'Common-effect RCT model')]:
                q = t[(t.rct_model == model) & (t.method == key)].iloc[0]
                r[cl + ': estimate (95% CrI)'] = f"{q.ratio_median:.2f} ({q.ratio_lo:.2f} to {q.ratio_hi:.2f})"
                r[cl + ': P(benefit)'] = f"{q.P_lt_1:.2f}"
            rows.append(r)
    d = pd.DataFrame(rows)
    return ('Table 2. RCT-only and borrowing analyses in the two clinical examples. RCT-only is the primary analysis in both examples; all borrowing analyses are sensitivity analyses.\n\n' + md_table(d) +
            '\n\nEstimates are posterior medians. P(benefit) is the posterior probability that the ratio is below 1. For magnesium, the RCT evidence is ISIS-4 and MAGIC and the external evidence is the 20 smaller trials. Abbreviations: CrI, credible interval; HR, hazard ratio; MAP, meta-analytic-predictive; OR, odds ratio; RCT, randomized controlled trial; w, prior weight of the vague component.')


SIMM = [('RCT-only', 'RCT-only (random effects)'), ('RCT-only common-effect (post hoc)', 'RCT-only (common effect; post hoc)'), ('Fixed PP a=0.3', 'Fixed power prior, α = 0.3'),
        ('Always-borrow a=1', 'Always borrow, α = 1'), ('NPP a~U(0,1)', 'Normalized power prior'), ('Robust MAP w=0.5', 'Robust MAP, w = 0.5'),
        ('KOTHA (predictive conflict)', 'KOTHA workflow (primary)'), ('KOTHA (mean-based conflict)', 'KOTHA workflow (mean-based test)'), ('Obs-only', 'Observational data only')]


def table3():
    p = pd.read_csv(J('results', 'simulation_performance_posthoc_ce_R1.csv'))
    v = pd.read_csv(J('tables', 'TableR1_3a_verdict_counts.csv')).set_index(['set', 'method'])
    out = []
    for st, lab in [('main', '(A) Main factorial: 48 scenarios; estimand, target-population effect'), ('underserved', '(B) Underrepresented stratum: 18 scenarios; estimand, effect in the stratum')]:
        q = p[p.set == st]; rows = []
        for k, nm in SIMM:
            d = q[q.method == k]; nul = d[d.target.abs() < 1e-12]; val = d[(d.target.abs() > 1e-12) & d.valid.astype(bool)]
            hv = v.loc[(st, k)] if (st, k) in v.index else None
            rows.append({'Method': nm, 'Maximum type I error': f3(nul.rejection.max()), 'Mean power (valid, non-null)': f3(val.rejection.mean()),
                         'Minimum coverage': f3(d.coverage.min()), 'Median RMSE': f3(d.rmse.median()), 'Maximum |bias|': f3(d.bias.abs().max()),
                         'Helps / harms / unclear': (f"{hv.helps} / {hv.harms} / {hv['no clear difference']}" if hv is not None else 'reference' if k == 'RCT-only' else '—')})
        out.append(lab + '\n\n' + md_table(pd.DataFrame(rows)))
    return ('Table 3. Operating characteristics of the compared methods in the prespecified simulation (1,000 replications per scenario).\n\n' + '\n\n'.join(out) +
            '\n\nVerdicts use the prespecified rules with random-effects RCT-only as reference (Supplementary Table S9 repeats them against the post hoc common-effect comparator). Maximum Monte Carlo standard errors: type I error 0.010, coverage 0.016. Abbreviations: MAP, meta-analytic-predictive; RMSE, root mean squared error.')

def table4():
    s = pd.read_csv(J('tables', 'TableG3_stagec_summary_by_method.csv')).set_index('method')
    v = pd.read_csv(J('tables', 'TableG3_stagec_verdicts_by_validity.csv')).set_index(['method', 'valid'])
    nm = [('Fixed PP a=0.3', 'Fixed power prior, α = 0.3'), ('Robust MAP w=0.5', 'Robust MAP alone, w = 0.5'), ('KOTHA without Stage C', 'KOTHA rule without Stage C'),
          ('KOTHA with Stage C', 'KOTHA rule with Stage C'), ('KOTHA with Stage C (NCO only)', 'KOTHA rule, negative-control condition only'),
          ('Robust MAP + Stage C', 'Robust MAP gated by Stage C only')]
    rows = []
    for k, n in nm:
        r = s.loc[k]; hv, hi = v.loc[(k, True)], v.loc[(k, False)]
        rows.append({'Method': n, 'Borrowing when valid': f3(r.beneficial_borrow_freq), 'Borrowing when invalid': f3(r.harmful_borrow_freq),
                     'Maximum type I error': f3(r.max_t1e), 'Mean RMSE, valid, small trials': f3(r.valid_uninf_mean_rmse),
                     'Helps / harms, valid': f"{hv.helps} / {hv.harms}", 'Helps / harms, invalid': f"{hi.helps} / {hi.harms}"})
    return ('Table 4. Targeted validation of Stage C (72 scenarios, 1,000 replications each).\n\n' + md_table(pd.DataFrame(rows)) +
            f"\n\nBorrowing frequencies are proportions of replications. Robust MAP alone combines the external evidence in every replication by construction and discounts it adaptively. Mean RMSE of RCT-only in the valid scenarios with 200 patients per trial arm: {f3(s.loc['KOTHA with Stage C'].valid_uninf_mean_rmse_rct)}. Verdicts use the prespecified rules with random-effects RCT-only as reference; 16 scenarios were valid and 56 invalid. Type I error was evaluable only in the matched and mismatched configurations with a null effect. Abbreviations: MAP, meta-analytic-predictive; RMSE, root mean squared error.")


# ---------------- docx post-processing ----------------
def ref_docx(path):
    with open(path, 'wb') as fh:
        fh.write(subprocess.run([pypandoc.get_pandoc_path(), '--print-default-data-file', 'reference.docx'], capture_output=True, check=True).stdout)
    d = Document(path)
    for st in d.styles:
        try:
            if st.type != 1: continue
        except Exception: continue
        f = st.font; f.name = 'Times New Roman'; f.color.rgb = RGBColor(0, 0, 0)
        rpr = st.element.get_or_add_rPr(); rf = rpr.find(qn('w:rFonts'))
        if rf is None: rf = OxmlElement('w:rFonts'); rpr.append(rf)
        for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'): rf.set(qn(a), 'Times New Roman')
        for a in ('w:asciiTheme', 'w:hAnsiTheme', 'w:cstheme', 'w:eastAsiaTheme'):
            if rf.get(qn(a)) is not None: del rf.attrib[qn(a)]
        f.size = Pt(12); f.italic = None if not st.name.startswith('Heading 3') else True
        pf = st.paragraph_format; pf.line_spacing_rule = WD_LINE_SPACING.DOUBLE; pf.space_before = Pt(0); pf.space_after = Pt(0)
        if st.name.startswith('Heading'): f.bold = True; pf.space_before = Pt(12)
        if st.name in ('Title',): f.size = Pt(14); f.bold = True
        if st.name in ('Caption', 'Table Caption', 'Image Caption', 'Compact'): f.size = Pt(10)
    d.save(path)


def finish(path, tables_small=True, line_numbers=False):
    d = Document(path)
    for s in d.sections:
        s.top_margin = s.bottom_margin = s.left_margin = s.right_margin = Inches(1)
        p = s.footer.paragraphs[0] if s.footer.paragraphs else s.footer.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run()
        for t, v in [('begin', None), (None, 'PAGE'), ('end', None)]:
            if t: e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), t)
            else: e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = v
            r._r.append(e)
        r.font.name = 'Times New Roman'; r.font.size = Pt(12)
        if line_numbers:
            ln = OxmlElement('w:lnNumType'); ln.set(qn('w:countBy'), '1'); ln.set(qn('w:restart'), 'continuous'); s._sectPr.append(ln)
    for t in d.tables:
        t.style = d.styles['Table'] if 'Table' in [s.name for s in d.styles] else t.style
        tbl = t._tbl; pr = tbl.tblPr; bd = OxmlElement('w:tblBorders')
        for e in ('top', 'bottom', 'insideH'):
            x = OxmlElement(f'w:{e}'); x.set(qn('w:val'), 'single'); x.set(qn('w:sz'), '4'); x.set(qn('w:color'), '000000'); bd.append(x)
        pr.append(bd)
        for row in t.rows:
            for c in row.cells:
                for p in c.paragraphs:
                    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
                    for r in p.runs:
                        r.font.size = Pt(9 if tables_small else 10); r.font.name = 'Times New Roman'
    for p in d.paragraphs:
        if re.match(r'^(Table|Figure) S?\d+\.', p.text) or p.style.name in ('Image Caption', 'Table Caption'):
            for r in p.runs: r.font.size = Pt(10)
            if p.runs and re.match(r'^(Table|Figure) S?\d+\.', p.text):
                pass
        for r in p.runs:
            r.font.color.rgb = RGBColor(0, 0, 0)
            if '\n' in r.text or '\r' in r.text: sys.exit(f'hard line break in run: {r.text[:60]!r}')
    d.save(path)


def to_docx(md, out, ref, **kw):
    tmp = os.path.join(OUT, '_tmp.md'); open(tmp, 'w').write(md)
    pypandoc.convert_file(tmp, 'docx', outputfile=out, extra_args=[f'--reference-doc={ref}', '--resource-path=' + FIGD, '-f', 'markdown+tex_math_dollars+pipe_tables-auto_identifiers'])
    os.remove(tmp); finish(out, **kw)


def pagebreak():
    return '\n\n```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n\n'


def main():
    ref = os.path.join(OUT, '_reference.docx'); ref_docx(ref)
    ms = open(os.path.join(SRC, 'manuscript_R1.md')).read()
    ms = cites(fill(ms))
    tabs = [table1(), table2(), table3(), table4()]
    tabs = [cites(t) if '[@' in t else t for t in tabs]
    body = ms.split('## 1. Introduction')[1].split('## Acknowledgments')[0]
    V['ms_words'] = f"{len(re.sub(r'[#*$]', ' ', body).split()):,}"
    ms = ms.replace('{{REFERENCES}}', references()).replace('{{TABLES}}', pagebreak().join(tabs))
    for h in ['## References', '## Tables', '## Figure captions']: ms = ms.replace('\n' + h, pagebreak() + h)
    ms = re.sub(r'^Running head: (.*)$', r'Running head: \1', ms, flags=re.M)
    open(os.path.join(OUT, 'manuscript_R1_rendered.md'), 'w').write(ms)
    to_docx(ms, os.path.join(OUT, 'KOTHA_JBS_R1_MANUSCRIPT.docx'), ref, line_numbers=True)
    mt = '# Main tables\n\n' + pagebreak().join(tabs)
    to_docx(mt, os.path.join(OUT, 'KOTHA_JBS_R1_MAIN_TABLES.docx'), ref)
    for name in ['supplement_R1', 'response_R1', 'cover_letter_R1', 'title_page_R1']:
        f = os.path.join(SRC, name + '.md')
        if not os.path.exists(f): continue
        txt = cites(fill(open(f).read()))
        if '{{SUPP_TABLES}}' in txt:
            import supp_tables_R1 as S
            txt = txt.replace('{{SUPP_TABLES}}', S.render(md_table, pagebreak()))
        outn = {'supplement_R1': 'KOTHA_JBS_R1_SUPPLEMENTARY_MATERIAL', 'response_R1': 'KOTHA_JBS_R1_RESPONSE_TO_REVIEWERS',
                'cover_letter_R1': 'KOTHA_JBS_R1_COVER_LETTER', 'title_page_R1': 'KOTHA_JBS_R1_TITLE_PAGE'}[name]
        open(os.path.join(OUT, name + '_rendered.md'), 'w').write(txt)
        to_docx(txt, os.path.join(OUT, outn + '.docx'), ref)
    json.dump({'derived_values': DERIVED, 'cited_keys_in_order': CITED, 'uncited_keys': [k for k in KEYS if k not in CITED],
               'overrides': {k: v['why'] for k, v in OVR.items()}}, open(os.path.join(OUT, 'build_audit_R1.json'), 'w'), indent=1)
    os.remove(ref)
    print('cited', len(CITED), 'uncited', [k for k in KEYS if k not in CITED])


if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    main()
