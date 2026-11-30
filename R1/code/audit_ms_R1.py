"""Gate 2B manuscript audits: figure/table citation order, literal numbers in sources, DOCX format checks."""
import os, re, json, zipfile
from docx import Document
R1 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda *p: os.path.join(R1, *p)
OUT = J('manuscript', 'out'); A = {}


def order(txt, pat):
    seen = []
    for m in re.finditer(pat, txt):
        if m.group(1) not in seen: seen.append(m.group(1))
    return seen


ms = open(J(OUT, 'manuscript_R1_rendered.md')).read()
body = ms.split('# References')[0] if '# References' in ms else ms.split('## References')[0]
cap_fig = re.findall(r'^Figure (\d)\. ', ms, re.M); cap_tab = re.findall(r'^Table (\d)\. ', open(J(OUT, 'manuscript_R1_rendered.md')).read(), re.M)
A['main_figures_first_mention_order'] = order(body, r'Figures? (\d)')
A['main_tables_first_mention_order'] = order(body, r'Tables? (\d)')
A['main_figure_captions'] = cap_fig
sp = open(J(OUT, 'supplement_R1_rendered.md')).read()
A['supp_tables_cited_in_main'] = order(body, r'Supplementary Tables? (S\d+)')
A['supp_tables_cited_in_supp_text'] = order(sp.split('## Supplementary tables')[0], r'Tables? (S\d+)')
A['supp_figures_cited_in_main'] = order(body, r'Supplementary Figures? (S\d)')
A['supp_table_captions'] = re.findall(r'^Table (S\d+)\. ', sp, re.M)
for pat, key in [(r'Tables? S(\d+) and S?(\d+)', 'pairs'), (r'Tables? S(\d+) to S?(\d+)', 'ranges')]:
    A['supp_table_multi_' + key] = re.findall(pat, body + sp)
allsupp = set(A['supp_tables_cited_in_main'] + A['supp_tables_cited_in_supp_text']) | {f'S{b}' for _, b in A['supp_table_multi_pairs']}
A['supp_tables_never_cited'] = [t for t in A['supp_table_captions'] if t not in allsupp]
A['supp_figures_never_cited'] = [f for f in ['S1', 'S2', 'S3', 'S4'] if f not in A['supp_figures_cited_in_main']]
A['main_figures_never_cited'] = [f for f in cap_fig if f not in A['main_figures_first_mention_order']]
lit = {}
for name in ['manuscript_R1', 'supplement_R1', 'response_R1', 'cover_letter_R1']:
    s = open(J('manuscript', 'src', name + '.md')).read()
    s = re.sub(r'\{\{\w+\}\}', ' ', s); s = re.sub(r'\[@[^\]]+\]', ' ', s); s = re.sub(r'\$[^$]+\$', ' ', s)
    lit[name] = sorted(set(re.findall(r'(?<![\w.])\d+\.\d+|\d+(?:,\d{3})+|\d+%', s)))
A['literal_numbers_in_sources'] = lit
fmt = {}
for f in sorted(os.listdir(OUT)):
    if not f.endswith('.docx'): continue
    d = Document(J(OUT, f)); xml = zipfile.ZipFile(J(OUT, f)).read('word/document.xml').decode()
    st = d.styles['Normal'].font
    fmt[f] = dict(normal_font=st.name, normal_size=st.size.pt if st.size else None,
                  runs_with_newline=sum(('\n' in r.text or '\r' in r.text) for p in d.paragraphs for r in p.runs),
                  markdown_artifacts=len(re.findall(r'\*\*|(?<!\w)__|\]\(|\{\{|^#', '\n'.join(p.text for p in d.paragraphs), re.M)),
                  omml=xml.count('<m:oMath>') + xml.count('<m:oMath '), tables=len(d.tables),
                  line_numbering='w:lnNumType' in xml, double_spacing='w:line="480"' in zipfile.ZipFile(J(OUT, f)).read('word/styles.xml').decode())
A['docx_format'] = fmt
json.dump(A, open(J(OUT, 'manuscript_audit_R1.json'), 'w'), indent=1)
print(json.dumps({k: v for k, v in A.items() if k != 'literal_numbers_in_sources'}, indent=0)[:3500])
print({k: v for k, v in lit.items()})
