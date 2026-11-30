"""Editable PPTX of main and supplementary figures; captions taken from the rendered manuscript/supplement."""
import os, re
from pptx import Presentation
from pptx.util import Inches, Pt
from PIL import Image
R1 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG = os.path.join(R1, 'manuscript', 'figures'); OUT = os.path.join(R1, 'manuscript', 'out')


def captions(path, pat):
    return {m.group(1): m.group(0).strip() for m in re.finditer(pat, open(path).read(), re.M)}


cap = captions(os.path.join(OUT, 'manuscript_R1_rendered.md'), r'^Figure (\d)\. .*$')
cap.update(captions(os.path.join(OUT, 'supplement_R1_rendered.md'), r'^Figure (S\d)\. .*$'))
prs = Presentation(); prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
for k in ['1', '2', '3', '4', '5', '6', 'S1', 'S2', 'S3', 'S4']:
    s = prs.slides.add_slide(prs.slide_layouts[6])
    f = os.path.join(FIG, f'Figure{k}.png'); w, h = Image.open(f).size
    bw, bh = 12.5, 5.6; sc = min(bw / w, bh / h)
    s.shapes.add_picture(f, Inches((13.333 - w * sc) / 2), Inches(0.3), Inches(w * sc), Inches(h * sc))
    tb = s.shapes.add_textbox(Inches(0.4), Inches(6.05), Inches(12.5), Inches(1.3)).text_frame
    tb.word_wrap = True; r = tb.paragraphs[0].add_run(); r.text = cap[k]
    r.font.size = Pt(12); r.font.name = 'Times New Roman'
prs.save(os.path.join(OUT, 'KOTHA_JBS_R1_MAIN_FIGURES.pptx')); print('pptx', len(prs.slides.__iter__.__self__._sldIdLst))
