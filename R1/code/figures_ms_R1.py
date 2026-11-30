#!/usr/bin/env python3
"""Manuscript figures (Gate 2B). Main: Figure 1 workflow, Figure 2 information vs relevance (power),
Figure 3 empirical forest, Figure 4 simulation summary (main set, incl. post hoc CE comparator),
Figure 5 underserved set. Supplementary S1-S4 reuse figures_R1.py outputs. All data read from results/."""
import os, sys, shutil
import numpy as np, pandas as pd
import matplotlib, matplotlib.figure; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figures_R1 as F
R1 = F.R1; RES = F.RES; OUT = os.path.join(R1, 'manuscript', 'figures'); os.makedirs(OUT, exist_ok=True)
C = F.C
plt.rcParams.update({'font.size': 10, 'font.family': 'DejaVu Sans', 'savefig.dpi': 300, 'savefig.bbox': 'tight', 'pdf.fonttype': 42})
_save = matplotlib.figure.Figure.savefig


def _save_png_pdf(self, fname, *a, **k):
    _save(self, fname, *a, **k)
    if str(fname).endswith('.png'):
        _save(self, str(fname)[:-4] + '.pdf', *a, **k)


matplotlib.figure.Figure.savefig = _save_png_pdf
SHORT = {'RCT-only': 'RCT-only (RE)', 'RCT-only common-effect (post hoc)': 'RCT-only (CE, post hoc)', 'Fixed PP a=0.3': 'Fixed PP α=0.3',
         'Always-borrow a=1': 'Always borrow α=1', 'NPP a~U(0,1)': 'NPP α~U(0,1)', 'Robust MAP w=0.5': 'Robust MAP w=0.5',
         'KOTHA (predictive conflict)': 'KOTHA workflow', 'Obs-only': 'Observational only'}
ORDER = ['RCT-only', 'RCT-only common-effect (post hoc)', 'Fixed PP a=0.3', 'Always-borrow a=1', 'NPP a~U(0,1)', 'Robust MAP w=0.5', 'KOTHA (predictive conflict)']


def figure1():
    fig, ax = plt.subplots(figsize=(11, 8.2)); ax.set_xlim(0, 11); ax.set_ylim(0, 8.2); ax.axis('off')
    def box(x, y, w, h, title, body, col):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.03,rounding_size=0.08', fc=col, ec='#555555', lw=1))
        ax.text(x + 0.15, y + h - 0.2, title, fontsize=10.5, fontweight='bold', va='top')
        ax.text(x + 0.15, y + h - 0.55, body, fontsize=8.8, va='top', linespacing=1.35)
    def arr(x1, y1, x2, y2):
        ax.annotate('', (x2, y2), (x1, y1), arrowprops=dict(arrowstyle='-|>', lw=1.3, color='#333333'))
    X, W = 0.3, 6.6
    st = [('A. Target estimand', 'Target population, treatment contrast, outcome, follow-up,\nsummary measure, intercurrent-event strategy', '#E8E8E8'),
          ('B. Information sufficiency and population relevance', 'B-info: information fraction against a prespecified effect (OIS/TSA)\nB-rel: eligibility, baseline risk, effect modifiers in the target', '#CFE3F2'),
          ('C. External evidence credibility', 'Design (confounding, selection, adherence, measurement, follow-up);\nnegative controls, case mix; prior-data conflict (necessary, not sufficient)', '#D3EDE3'),
          ('D. Borrowing decision', 'Do not borrow if B is adequate on both axes, if conflict is detected,\nor if C judges the design not credible; otherwise robust MAP', '#F7E6C2'),
          ('E. Sensitivity and tipping points', 'RCT-only (random and common effect), fixed-α grid, NPP,\nrobust-MAP weight; α needed to change the conclusion', '#F2DCE8'),
          ('F. Interpretation and future research', 'Separate statements for the RCT population and the target population;\nstate the evidence gap and the trial that would close it', '#F3D9C4')]
    h, gap = 1.05, 0.27
    ys = [8.2 - 0.15 - (i + 1) * h - i * gap for i in range(6)]
    for (t, b, c), y in zip(st, ys):
        box(X, y, W, h, t, b, c)
    for i in range(5):
        arr(X + W / 2, ys[i], X + W / 2, ys[i + 1] + h)
    box(7.4, ys[1] - 0.1, 3.3, h + 0.2, 'RCT evidence', 'Arm-level events or published\nestimates; eligibility criteria;\nbaseline risk', '#CFE3F2')
    box(7.4, ys[2] - 0.1, 3.3, h + 0.2, 'External evidence', 'Adjusted observational estimates\nor non-randomized/other trials;\ndesign and population', '#D3EDE3')
    box(7.4, ys[4] + 0.0, 3.3, 2 * h + gap, 'Outputs reported', 'Information fraction; relevance\njudgement; credibility judgement;\nconflict p-value; posterior under\nevery analysis; tipping α;\nrequired trial size by risk group', '#FFFFFF')
    arr(7.4, ys[1] + h / 2, X + W, ys[1] + h / 2); arr(7.4, ys[2] + h / 2, X + W, ys[2] + h / 2)
    fig.savefig(os.path.join(OUT, 'Figure1.png')); plt.close()


def _perf():
    p = pd.read_csv(os.path.join(RES, 'simulation_performance_posthoc_ce_R1.csv'))
    p['sub'] = p['sub'].fillna('main'); return p


def figure4():
    p = _perf(); m = p[p.set == 'main']
    fig, axs = plt.subplots(1, 3, figsize=(14, 5.2), sharey=True)
    y = np.arange(len(ORDER))[::-1]
    null = m[m.target.abs() < 1e-12]; non = m[m.target.abs() > 1e-12]
    for ax, (dat, col, xl, ref, title) in zip(axs, [(null, 'rejection', 'Type I error (24 null scenarios)', 0.05, 'A. Type I error'),
                                                  (m, 'rmse', 'RMSE for the target-population effect (48 scenarios)', None, 'B. RMSE'),
                                                  (m, 'coverage', 'Coverage of 95% interval (48 scenarios)', 0.95, 'C. Coverage')]):
        for yy, me in zip(y, ORDER):
            d = dat[dat.method == me]
            for valid, mk, c in [(True, 'o', C[0]), (False, 'x', C[1])]:
                v = d[d.valid.astype(bool) == valid][col]
                ax.plot(v, yy + (0.12 if valid else -0.12) + np.zeros(len(v)), mk, color=c, ms=5, alpha=0.75,
                        label=('borrowing valid' if valid else 'borrowing invalid') if me == ORDER[0] else None)
        if ref is not None: ax.axvline(ref, color='k', lw=0.8, ls='--')
        ax.set_title(title, fontweight='bold', loc='left'); ax.set_xlabel(xl); ax.grid(alpha=0.3)
        if col != 'rmse': ax.set_xlim(-0.03, 1.03)
    axs[0].set_yticks(y); axs[0].set_yticklabels([SHORT[k] for k in ORDER]); axs[0].legend(loc='lower right', fontsize=8)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, 'Figure4.png')); plt.close()


def figure5():
    p = _perf(); u = p[p.set == 'underserved']
    subs = ['U-a precision', 'U-b mismatch', 'U-c mismatch+HTE']
    titles = ['A. High-risk group represented but sparse', 'B. Excluded, same effect', 'C. Excluded, different effect']
    fig, axs = plt.subplots(1, 3, figsize=(14, 5.2), sharey=True)
    y = np.arange(len(ORDER) + 1)[::-1]; meths = ORDER + ['Obs-only']
    for ax, sub, t in zip(axs, subs, titles):
        d = u[u['sub'] == sub]
        for yy, me in zip(y, meths):
            dm = d[d.method == me]
            for b, c, mk in [(0.0, C[0], 'o'), (-0.10, C[3], 's'), (-0.25, C[1], 'x')]:
                v = dm[np.isclose(dm.obs_bias, b)].bias
                ax.plot(v, np.full(len(v), yy), mk, color=c, ms=6, alpha=0.8, label=f'observational bias {b:g}' if me == meths[0] else None)
        ax.axvline(0, color='k', lw=0.8); ax.set_title(t, fontweight='bold', loc='left', fontsize=10)
        ax.set_xlabel('Bias for the high-risk-group effect (log OR)'); ax.grid(alpha=0.3); ax.set_xlim(-0.3, 0.45)
    axs[0].set_yticks(y); axs[0].set_yticklabels([SHORT[k] for k in meths]); axs[2].legend(loc='lower right', fontsize=8)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, 'Figure5.png')); plt.close()


def figure6():
    b = pd.read_csv(os.path.join(R1, 'tables', 'TableG3_stagec_borrow_by_cfg_bias.csv'))
    o = pd.read_csv(os.path.join(R1, 'tables', 'TableG3_stagec_operating_characteristics.csv'))
    cfgs = [('M', 'Matched case mix'), ('X', 'Mismatched case mix'), ('U', 'Stratum U target')]
    ms = [('KOTHA without Stage C', 'KOTHA rule without Stage C', C[0]), ('KOTHA with Stage C', 'KOTHA rule with Stage C', C[1]),
          ('Robust MAP + Stage C', 'Robust MAP gated by Stage C', C[3])]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13, 5.0))
    xs = np.arange(9); wd = 0.26
    for j, (k, lab, col) in enumerate(ms):
        r = b[b.method == k].set_index('cfg')
        vals = [r.loc[c, bb] for c, _ in cfgs for bb in ('0.0', '-0.1', '-0.25')]
        a1.bar(xs + (j - 1) * wd, vals, wd, color=col, label=lab)
    a1.set_xticks(xs); a1.set_xticklabels([f'{bb}\n{nm}' if bb == '-0.10' else bb for _, nm in cfgs for bb in ('0', '-0.10', '-0.25')], fontsize=8.5)
    a1.set_ylim(0, 1.05); a1.set_ylabel('Proportion of replications borrowing'); a1.set_xlabel('Observational bias (log OR) within population configuration')
    a1.set_title('A. Borrowing frequency', fontweight='bold', loc='left', fontsize=10); a1.legend(fontsize=8, loc='upper right'); a1.grid(axis='y', alpha=0.3)
    v = o[o.valid.astype(bool)]
    mm = [('RCT-only', 'RCT-only', '#7F7F7F'), ('Robust MAP w=0.5', 'Robust MAP alone', C[2])] + ms[:2]
    groups = [(c, n) for c in ('M', 'U') for n in (200, 2500)]
    xs2 = np.arange(len(groups)); wd2 = 0.2
    for j, (k, lab, col) in enumerate(mm):
        vals = [v[(v.method == k) & (v.cfg == c) & (v.n_arm == n)].rmse.mean() for c, n in groups]
        a2.bar(xs2 + (j - 1.5) * wd2, vals, wd2, color=col, label=lab)
    a2.set_xticks(xs2); a2.set_xticklabels([f"{'Matched' if c == 'M' else 'Stratum U'}\n{n:,} per arm" for c, n in groups], fontsize=8.5)
    a2.set_ylabel('Mean RMSE (log OR)'); a2.set_title('B. RMSE in valid scenarios', fontweight='bold', loc='left', fontsize=10)
    a2.legend(fontsize=8, loc='upper left'); a2.grid(axis='y', alpha=0.3)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, 'Figure6.png')); plt.close()


if __name__ == '__main__':
    F.fig2(); F.fig3(); F.fig4(); F.fig5(); F.fig6()
    figure1(); figure4(); figure5(); figure6()
    for src, dst in [('Fig3_R1_power_information.png', 'Figure2.png'), ('Fig4_R1_forest_borrowing.png', 'Figure3.png'),
                     ('Fig5_R1_tipping_point.png', 'FigureS1.png'), ('Fig2_R1_populations_event_rates.png', 'FigureS2.png'),
                     ('Fig6_R1_simulation_main.png', 'FigureS3.png'), ('Fig7_R1_simulation_underserved.png', 'FigureS4.png')]:
        for ext in ('.png', '.pdf'):
            shutil.copy(os.path.join(F.FIG, src[:-4] + ext), os.path.join(OUT, dst[:-4] + ext))
    print(sorted(os.listdir(OUT)))
