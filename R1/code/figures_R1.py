#!/usr/bin/env python3
"""R1 figures (scientific content for Gate 2B; final layout/numbering set in Gate 2B)."""
import os, sys, json, argparse
import numpy as np, pandas as pd
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker
from matplotlib.patches import FancyBboxPatch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kotha_borrow as kb
from scipy import stats
R1 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(R1, 'results'); FIG = os.path.join(R1, 'figures'); D = os.path.join(R1, 'data')
os.makedirs(FIG, exist_ok=True)
plt.rcParams.update({'font.size': 10, 'font.family': 'sans-serif', 'savefig.dpi': 300, 'savefig.bbox': 'tight'})
C = ['#0072B2', '#D55E00', '#009E73', '#E69F00', '#CC79A7', '#56B4E9', '#000000', '#999999']


def fig1():
    fig, ax = plt.subplots(figsize=(12, 7)); ax.axis('off'); ax.set_xlim(0, 12); ax.set_ylim(0, 8)
    def box(x, y, w, h, title, body, col):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.05', fc=col, ec='black', alpha=0.25))
        ax.text(x + w / 2, y + h - 0.25, title, ha='center', va='top', fontweight='bold')
        ax.text(x + w / 2, y + h - 0.65, body, ha='center', va='top', fontsize=8)
    def arr(x1, y1, x2, y2, lab=''):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle='->', lw=1.4))
        if lab: ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.12, lab, fontsize=7, ha='center')
    box(0.2, 6.3, 3.2, 1.4, 'RCT evidence', 'trial estimates, events,\neligibility criteria', C[0])
    box(8.6, 6.3, 3.2, 1.4, 'Observational evidence', 'adjusted estimates, design,\npopulation, follow-up', C[2])
    box(4.4, 6.3, 3.2, 1.4, 'Stage A: target estimand', 'population, contrast, outcome,\nfollow-up, summary measure', C[7])
    box(0.2, 3.6, 3.6, 2.1, 'Stage B: RCT evidence', 'B-info: information fraction vs\nprespecified clinically relevant effect\nB-rel: population relevance\n(eligibility, baseline risk, modifiers)', C[0])
    box(8.2, 3.6, 3.6, 2.1, 'Stage C: external evidence', 'design-based credibility\n(confounding, selection, estimand)\n+ statistical prior-data conflict\n(not proof of exchangeability)', C[2])
    box(4.2, 3.6, 3.6, 2.1, 'Borrowing eligibility', 'borrow only if (info inadequate OR\nrelevance inadequate) AND no conflict\nAND design-credible;\nelse RCT-only + flag', C[3])
    box(4.2, 1.3, 3.6, 1.8, 'Stage D-E: estimation', 'RCT-only | robust MAP (primary)\nfixed-alpha grid, NPP (sensitivity)\ntipping-point alpha', C[4])
    box(0.2, 0.2, 3.6, 2.4, 'Stage F: interpretation', 'evidence of effect / of population-\nspecific effect / insufficient /\nincompatible / targeted research\nneeded (GRADE terminology)', C[5])
    box(8.2, 0.2, 3.6, 2.4, 'Research planning', 'required events and N by baseline\nrisk; subgroup precision;\ndedicated trials for\nunderrepresented populations', C[1])
    arr(1.8, 6.3, 1.8, 5.7); arr(10.2, 6.3, 10.2, 5.7); arr(6.0, 6.3, 6.0, 5.7)
    arr(3.8, 4.6, 4.2, 4.6, 'state B1-B4'); arr(8.2, 4.6, 7.8, 4.6, 'conflict p'); arr(10.2, 6.3, 6.6, 3.1, '');  ax.text(8.9, 3.05, 'external evidence\n(only if eligible)', fontsize=7)
    arr(6.0, 3.6, 6.0, 3.1); arr(4.2, 2.2, 3.8, 1.8); arr(7.8, 2.2, 8.2, 1.8)
    ax.text(6, 7.95, 'KOTHA R1 decision workflow', ha='center', fontsize=13, fontweight='bold')
    fig.savefig(os.path.join(FIG, 'Fig1_R1_workflow.png')); plt.close()


def fig2():
    er = pd.read_csv(os.path.join(RES, 'statins_event_rates_R1.csv')).dropna(subset=['deaths'])
    li = pd.read_csv(os.path.join(RES, 'magnesium_study_level_R1.csv'))
    fig, (a, b) = plt.subplots(1, 2, figsize=(13, 5))
    x = np.arange(len(er)); w = 0.38
    a.bar(x - w / 2, 100 * er.crude_proportion, w, color=C[7], label='Crude proportion died (%) over each study\'s follow-up')
    a.bar(x + w / 2, er.approx_rate_per_100py, w, color=[C[0] if r == 'RCT' else C[2] for r in er.role], label='Approx. deaths per 100 person-years')
    a.set_xticks(x); a.set_xticklabels([f"{s}\n{r}\n{f}" for s, r, f in zip(er.source_id, er.role, er.followup_type)], fontsize=7.5)
    a.set_ylabel('%  /  per 100 person-years'); a.set_title('A. Statins in heart failure:\nall-cause mortality (corrected, both arms)', fontweight='bold', fontsize=10, loc='left')
    a.legend(fontsize=7, loc='upper left'); a.set_ylim(0, max(100 * er.crude_proportion.max(), er.approx_rate_per_100py.max()) * 1.25)
    for xi, (cp, rt) in enumerate(zip(er.crude_proportion, er.approx_rate_per_100py)):
        a.text(xi - w / 2, 100 * cp + 0.6, f'{100*cp:.1f}', ha='center', fontsize=7); a.text(xi + w / 2, rt + 0.6, f'{rt:.1f}', ha='center', fontsize=7)
    n = li.n_treat + li.n_ctrl
    sc = b.scatter(li.year, 100 * li.ctrl_risk, s=20 + 300 * np.sqrt(n / n.max()), c=np.where(li.large_trial, C[1], C[0]), alpha=0.7, edgecolor='k')
    for _, r in li[li.large_trial].iterrows():
        b.annotate(r.study + (' (dataset year 2000; Lancet 2002)' if r.study == 'MAGIC' else ''), (r.year, 100 * r.ctrl_risk), xytext=(5, 5), textcoords='offset points', fontsize=8)
    b.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True)); b.set_xlabel('Publication year (dataset)'); b.set_ylabel('Control-group mortality (%)')
    b.set_title('B. IV magnesium in AMI:\ncontrol-group risk by trial (Li 2007, 22 RCTs)', fontweight='bold', fontsize=10, loc='left')
    b.scatter([], [], c=C[0], label='Small trials (N<5,000)'); b.scatter([], [], c=C[1], label='Large trials (ISIS-4, MAGIC)'); b.legend(fontsize=8)
    b.set_ylim(-1, 100 * li.ctrl_risk.max() * 1.1)
    fig.tight_layout(); fig.savefig(os.path.join(FIG, 'Fig2_R1_populations_event_rates.png')); plt.close()


def fig3():
    tab = pd.read_csv(os.path.join(RES, 'design_illustration_R1.csv'))
    N = int(pd.read_csv(os.path.join(D, 'statins_rct_R1.csv')).n_total.sum())
    cf = pd.read_csv(os.path.join(RES, 'magnesium_counterfactual_information_R1.csv'))
    fig, (a, b) = plt.subplots(1, 2, figsize=(13, 5))
    hr = np.linspace(0.70, 1.0, 61)
    for i, (lab, r) in enumerate(tab.drop_duplicates('scenario')[['scenario', 'rate_per_100py']].values):
        lam = r / 100; pc = 1 - np.exp(-lam * 3); pt = 1 - np.exp(-lam * hr * 3); Dv = N * (pc + pt) / 2
        pw = stats.norm.cdf(np.abs(np.log(hr)) / (2 / np.sqrt(Dv)) - 1.96)
        a.plot(hr, 100 * pw, color=C[i], lw=2, label=f"{lab} (3-y risk {100*pc:.0f}%)")
    a.axhline(80, ls='--', color=C[7]); a.axvline(0.85, ls=':', color='k'); a.text(0.852, 60, 'prespecified\nclinically relevant\nHR 0.85', fontsize=7)
    a.set_ylim(-2, 105); a.set_xlabel('True hazard ratio'); a.set_ylabel('Power (%)')
    a.set_title(f'A. Statins: power at existing RCT size (N = {N:,}) by baseline risk', fontweight='bold'); a.legend(fontsize=7, loc='lower left')
    orr = np.linspace(0.75, 1.0, 51)
    for i, (lab, p) in enumerate(cf.drop_duplicates('scenario')[['scenario', 'control_risk']].values):
        for Nn, ls in [(int(cf.N.max()), '-'), (int(cf.N.min()), '--')]:
            pt = p * orr / (1 - p + p * orr); n2 = Nn / 2
            se = np.sqrt(1 / (n2 * p) + 1 / (n2 * (1 - p)) + 1 / (n2 * pt) + 1 / (n2 * (1 - pt)))
            b.plot(orr, 100 * stats.norm.cdf(np.abs(np.log(orr)) / se - 1.96), ls=ls, color=C[i], lw=2,
                   label=f"{lab} ({100*p:.1f}%), N={Nn:,}")
    b.axhline(80, ls='--', color=C[7]); b.axvline(0.85, ls=':', color='k'); b.set_ylim(-2, 105)
    b.set_xlabel('True odds ratio'); b.set_ylabel('Power (%)'); b.set_title('B. Magnesium: power by control risk and trial size', fontweight='bold'); b.legend(fontsize=6.5, loc='lower left')
    fig.tight_layout(); fig.savefig(os.path.join(FIG, 'Fig3_R1_power_information.png')); plt.close()


def _forest(ax, rows, title, xlab):
    yv = np.arange(len(rows))[::-1]
    for yy, (lab, est, lo, hi, col, mk) in zip(yv, rows):
        ax.plot([lo, hi], [yy, yy], color=col, lw=1.6); ax.plot(est, yy, mk, color=col, ms=6)
        ax.text(1.75, yy, f'{est:.2f} ({lo:.2f}-{hi:.2f})', va='center', fontsize=7)
    ax.set_yticks(yv); ax.set_yticklabels([r[0] for r in rows], fontsize=7); ax.axvline(1, color='k', lw=0.8)
    ax.set_xscale('log'); ax.set_xlim(0.25, 2.6); ax.set_xticks([0.4, 0.6, 0.8, 1, 1.25, 1.6]); ax.set_xticklabels(['0.4', '0.6', '0.8', '1', '1.25', '1.6'])
    ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter()); ax.set_title(title, fontweight='bold', fontsize=10); ax.set_xlabel(xlab)


def fig4():
    st = pd.read_csv(os.path.join(RES, 'statins_borrowing_methods_R1.csv')); mg = pd.read_csv(os.path.join(RES, 'magnesium_borrowing_methods_R1.csv'))
    rct = pd.read_csv(os.path.join(D, 'statins_rct_R1.csv')); obs = pd.read_csv(os.path.join(D, 'statins_obs_R1.csv'))
    keep = ['RCT-only (Bayesian RE)', 'Fixed-alpha power prior (alpha=0.3)', 'Fixed-alpha power prior (alpha=1.0)', 'Normalised power prior (alpha~U(0,1))', 'Robust MAP (w_vague=0.5)']
    fig, axs = plt.subplots(1, 2, figsize=(14, 8))
    for ax, tab, studies, title, xl in [
        (axs[0], st, [(f"{r.source_id} [{r.role}]", r.hr, r.hr_lo, r.hr_hi, C[0] if r.role == 'RCT' else C[2], 's') for _, r in pd.concat([rct, obs[obs.primary_analysis == 'yes']]).iterrows()],
         'A. Statins in HF (HR; 95% CI for studies, 95% CrI for synthesis)', 'Hazard ratio (log scale)'),
        (axs[1], mg, None, 'B. IV magnesium: large trials + small-trial external prior (OR)', 'Odds ratio (log scale)')]:
        if studies is None:
            li = pd.read_csv(os.path.join(RES, 'magnesium_study_level_R1.csv'))
            big = li[li.large_trial]
            studies = [(("MAGIC 2002" if r.study.upper().startswith("MAGIC") else f"{r.study} {r.year}") + " [large RCT]", np.exp(r.log_or), np.exp(r.log_or - 1.96 * r.se), np.exp(r.log_or + 1.96 * r.se), C[1], 's') for _, r in big.iterrows()]
            emp = json.load(open(os.path.join(RES, 'empirical_results_R1.json')))['magnesium']['external_summary']
            studies.append(('External: 20 small RCTs (posterior mean, 95% CrI)', np.exp(emp['m_E']), np.exp(emp['m_E'] - 1.96 * np.sqrt(emp['V_E'])), np.exp(emp['m_E'] + 1.96 * np.sqrt(emp['V_E'])), C[0], 's'))
        rows = list(studies)
        for model, mk in [('random-effects HN(0.5)', 'D'), ('common-effect', 'o')]:
            t = tab[tab.rct_model == model].set_index('method')
            for i, k in enumerate(keep):
                r = t.loc[k]; rows.append((f"{k} [{'RE' if mk=='D' else 'CE'}]", r.ratio_median, r.ratio_lo, r.ratio_hi, C[3 + i % 4] if i else C[6], mk))
        _forest(ax, rows, title, xl)
    fig.tight_layout(); fig.savefig(os.path.join(FIG, 'Fig4_R1_forest_borrowing.png')); plt.close()


def fig5():
    emp = json.load(open(os.path.join(RES, 'empirical_results_R1.json')))
    fig, axs = plt.subplots(1, 2, figsize=(13, 5))
    for ax, case, (yR, sR, ext), title in [(axs[0], 'statins', _st_inputs(), 'A. Statins'), (axs[1], 'magnesium', _mg_inputs(), 'B. Magnesium (external = small RCTs)')]:
        al = np.round(np.arange(0, 1.0001, 0.02), 2)
        for model, ls in [(('halfnormal', 0.5), '-'), (('zero', 0), '--')]:
            p = []
            for a in al:
                m, *_ = kb.fixed_power_prior(yR, sR, ext, a, tau_prior=model); p.append(m.cdf(0.0)[0])
            ax.plot(al, 100 * np.array(p), ls, color=C[0], lw=2, label=f"P(effect<1), RCT {'random-effects' if ls=='-' else 'common-effect'}")
        for w, col in [(0.2, C[3]), (0.5, C[1]), (0.8, C[4])]:
            m, *_ = kb.robust_map(yR, sR, ext, w_vague=w); ax.axhline(100 * m.cdf(0.0)[0], color=col, ls=':', lw=1.5, label=f'robust MAP w={w} (RE)')
        ax.axhline(97.5, color='k', lw=0.8); ax.axhline(95, color=C[7], lw=0.8)
        ta = emp[case]['tipping_alpha_975']
        if ta is not None: ax.axvline(ta, color='k', ls='-.', lw=1); ax.text(ta - 0.01, 50, f'tipping alpha\n(97.5%) = {ta:.2f}', fontsize=8, ha='right')
        ax.set_ylim(-2, 105); ax.set_xlabel('Fixed power-prior alpha'); ax.set_ylabel('Posterior probability of benefit (%)')
        ax.set_title(title + ': borrowing sensitivity and tipping point', fontweight='bold'); ax.legend(fontsize=7, loc='lower right')
    fig.tight_layout(); fig.savefig(os.path.join(FIG, 'Fig5_R1_tipping_point.png')); plt.close()


def _st_inputs():
    rct = pd.read_csv(os.path.join(D, 'statins_rct_R1.csv')); obs = pd.read_csv(os.path.join(D, 'statins_obs_R1.csv'))
    obs = obs[obs.primary_analysis == 'yes']
    se = lambda d: (np.log(d.hr_hi) - np.log(d.hr_lo)) / (2 * stats.norm.ppf(1 - (1 - d.ci_level) / 2))
    yR, sR = np.log(rct.hr.values), se(rct).values
    return yR, sR, kb.external_summary(np.log(obs.hr.values), se(obs).values)


def _mg_inputs():
    li = pd.read_csv(os.path.join(RES, 'magnesium_study_level_R1.csv')); b = li.large_trial.values
    return li.log_or.values[b], li.se.values[b], kb.external_summary(li.log_or.values[~b], li.se.values[~b])


def fig6():
    perf = pd.read_csv(os.path.join(RES, 'simulation_performance_R1.csv'))
    meths = ['RCT-only', 'Fixed PP a=0.3', 'Always-borrow a=1', 'NPP a~U(0,1)', 'Robust MAP w=0.5', 'KOTHA (predictive conflict)', 'KOTHA (mean-based conflict)']
    m = perf[perf.set == 'main'].copy()
    m['lab'] = m.apply(lambda r: f"{'null' if r.theta0 == 0 else 'OR0.8'}|D={r.delta:g}|b={r.obs_bias:g}|piO={r.pi_O:g}|n={r.n_arm}", axis=1)
    order = m[m.method == 'RCT-only'].sort_values(['theta0', 'n_arm', 'delta', 'pi_O', 'obs_bias']).lab.tolist()
    fig, axs = plt.subplots(1, 4, figsize=(20, 13), sharey=True)
    for ax, (col, xl, ref) in zip(axs, [('bias', 'Bias (log-OR) vs E_T', 0), ('rmse', 'RMSE', None), ('coverage', 'Coverage of E_T', 0.95), ('rejection', 'Rejection rate (type I error if null; power otherwise)', 0.05)]):
        for i, me in enumerate(meths):
            d = m[m.method == me].set_index('lab').loc[order]
            ax.plot(d[col], np.arange(len(order)) + (i - 3) * 0.1, 'o', ms=3.5, color=C[i], label=me)
        if ref is not None: ax.axvline(ref, color='k', lw=0.8)
        ax.set_xlabel(xl); ax.grid(alpha=0.3)
    axs[0].set_yticks(np.arange(len(order))); axs[0].set_yticklabels(order, fontsize=6)
    axs[0].legend(fontsize=7, loc='lower left'); axs[0].set_title('A. Bias', fontweight='bold'); axs[1].set_title('B. RMSE', fontweight='bold')
    axs[2].set_title('C. 95% CrI coverage', fontweight='bold'); axs[3].set_title('D. Rejection rate', fontweight='bold')
    fig.suptitle('Main factorial (target: target-population average E_T; RCTs exclude the high-risk stratum). 1,000 replications/scenario', y=1.0)
    fig.tight_layout(); fig.savefig(os.path.join(FIG, 'Fig6_R1_simulation_main.png')); plt.close()
    u = perf[perf.set == 'underserved'].copy()
    u['lab'] = u.apply(lambda r: f"{r['sub']}|{'null' if r.theta0 == 0 else 'OR0.8'}|b={r.obs_bias:g}", axis=1)
    order = u[u.method == 'RCT-only'].sort_values(['sub', 'theta0', 'obs_bias']).lab.tolist()
    fig, axs = plt.subplots(1, 4, figsize=(20, 7), sharey=True)
    for ax, (col, xl, ref) in zip(axs, [('bias', 'Bias vs E_U', 0), ('rmse', 'RMSE', None), ('coverage', 'Coverage of E_U', 0.95), ('rejection', 'Rejection rate', 0.05)]):
        for i, me in enumerate(meths):
            d = u[u.method == me].set_index('lab').loc[order]
            ax.plot(d[col], np.arange(len(order)) + (i - 3) * 0.1, 'o', ms=4, color=C[i], label=me)
        if ref is not None: ax.axvline(ref, color='k', lw=0.8)
        ax.set_xlabel(xl); ax.grid(alpha=0.3)
    axs[0].set_yticks(np.arange(len(order))); axs[0].set_yticklabels(order, fontsize=7); axs[0].legend(fontsize=7, loc='lower left')
    for ax, t in zip(axs, ['A. Bias', 'B. RMSE', 'C. Coverage', 'D. Rejection rate']): ax.set_title(t, fontweight='bold')
    fig.suptitle('Underserved-population set (target: effect in the high-risk stratum E_U)', y=1.0)
    fig.tight_layout(); fig.savefig(os.path.join(FIG, 'Fig7_R1_simulation_underserved.png')); plt.close()


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--sim', action='store_true'); a = ap.parse_args()
    if a.sim:
        fig6()
    else:
        fig1(); fig2(); fig3(); fig4(); fig5()
    print('figures written:', sorted(os.listdir(FIG)))
