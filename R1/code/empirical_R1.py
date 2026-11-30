#!/usr/bin/env python3
"""KOTHA R1 empirical analyses (statins in HF; IV magnesium in AMI) using the common interface."""
import os, sys, json
import numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kotha_borrow as kb

R1 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(R1, 'data'); RES = os.path.join(R1, 'results'); os.makedirs(RES, exist_ok=True)
MCID = 0.85            # prespecified clinically relevant ratio (not the observational estimate)
MCID_SENS = 0.90
ALPHAS = [0.0, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0]
TAU_PRIOR = ('halfnormal', 0.5)


def se_from_ci(lo, hi, level):
    z = stats.norm.ppf(1 - (1 - level) / 2)
    return (np.log(hi) - np.log(lo)) / (2 * z)


def log_or(et, nt, ec, nc):
    et, nt, ec, nc = map(lambda x: np.asarray(x, float), (et, nt, ec, nc))
    cc = np.where((et == 0) | (ec == 0) | (et == nt) | (ec == nc), 0.5, 0.0)
    a, b, c, d = et + cc, nt - et + cc, ec + cc, nc - ec + cc
    return np.log(a * d / (b * c)), np.sqrt(1 / a + 1 / b + 1 / c + 1 / d)


def ex(x):
    return float(np.exp(x))


def method_table(yR, sR, ext, case, tau_prior=None):
    TP = TAU_PRIOR if tau_prior is None else tau_prior
    rows = []
    def add(name, mix, strength, family):
        s = kb.summarise(mix)
        rows.append({'case': case, 'rct_model': 'random-effects HN(0.5)' if TP[0]=='halfnormal' else 'common-effect', 'method': name, 'family': family, 'ratio_median': ex(s['median']),
                     'ratio_lo': ex(s['lo']), 'ratio_hi': ex(s['hi']), 'post_mean_log': s['mean'], 'post_sd_log': s['sd'],
                     'P_lt_1': s['p_lt_1.00'], 'P_lt_0.90': s['p_lt_0.90'], 'P_lt_0.85': s['p_lt_0.85'], 'P_lt_0.80': s['p_lt_0.80'],
                     'borrowing_strength': strength, 'interval': '95% CrI'})
    m0, *_ = kb.rct_only(yR, sR, tau_prior=TP); add('RCT-only (Bayesian RE)', m0, 0.0, 'reference')
    v0 = m0.moments()[1]
    for a in ALPHAS[1:]:
        m, *_ = kb.fixed_power_prior(yR, sR, ext, a, tau_prior=TP)
        add(f'Fixed-alpha power prior (alpha={a})', m, a, 'fixed-alpha sensitivity')
    m, cw, al = kb.normalised_power_prior(yR, sR, ext, tau_prior=TP)
    add('Normalised power prior (alpha~U(0,1))', m, float(np.sum(cw * al)), 'adaptive comparator')
    for w in [0.2, 0.5, 0.8]:
        m, cw, *_ = kb.robust_map(yR, sR, ext, w_vague=w, tau_prior=TP)
        tag = 'primary' if w == 0.5 else 'robust-weight sensitivity'
        add(f'Robust MAP (w_vague={w})', m, float(cw[0]), tag)
    return pd.DataFrame(rows), v0, m0


def tipping_alpha(yR, sR, ext, threshold=0.975, grid=np.round(np.arange(0.0, 1.0001, 0.01), 2)):
    for a in grid:
        m, *_ = kb.fixed_power_prior(yR, sR, ext, a, tau_prior=TAU_PRIOR)
        if m.cdf(0.0)[0] >= threshold:
            return float(a)
    return None


def tsa(y, s, ois_info_events, events_cum, order_label):
    """Cumulative FE and DL Z with Lan-DeMets O'Brien-Fleming-type approximate boundary z/sqrt(t)."""
    rows = []
    for k in range(1, len(y) + 1):
        fe = kb.fixed_effect(y[:k], s[:k]); dl = kb.dersimonian_laird(y[:k], s[:k]) if k > 1 else fe
        t = events_cum[k - 1] / ois_info_events
        b = kb.Z975 / np.sqrt(min(t, 1.0)) if t > 0 else np.inf
        rows.append({'k': k, 'label': order_label[k - 1], 'events_cum': events_cum[k - 1], 'info_fraction': t,
                     'z_FE': fe['z'], 'z_DL': dl['z'], 'obf_boundary': b})
    return pd.DataFrame(rows)


def statins():
    rct = pd.read_csv(os.path.join(D, 'statins_rct_R1.csv'))
    obs_all = pd.read_csv(os.path.join(D, 'statins_obs_R1.csv'))
    obs = obs_all[obs_all.primary_analysis == 'yes']
    yR = np.log(rct.hr.values); sR = se_from_ci(rct.hr_lo, rct.hr_hi, rct.ci_level).values
    yE = np.log(obs.hr.values); sE = se_from_ci(obs.hr_lo, obs.hr_hi, obs.ci_level).values
    out = {'case': 'statins'}
    fe = kb.fixed_effect(yR, sR); dl = kb.dersimonian_laird(yR, sR); dlE = kb.dersimonian_laird(yE, sE)
    out['rct_FE'] = {k: (ex(v) if k in ('est', 'lo', 'hi') else v) for k, v in fe.items()}
    out['rct_DL'] = {k: (ex(v) if k in ('est', 'lo', 'hi') else v) for k, v in dl.items()}
    out['obs_DL'] = {k: (ex(v) if k in ('est', 'lo', 'hi') else v) for k, v in dlE.items()}
    ext = kb.external_summary(yE, sE, tau_prior=TAU_PRIOR); out['external_summary'] = ext
    tab, v0, m0 = method_table(yR, sR, ext, 'statins')
    comp = kb.compatibility(m0.moments()[0], v0, ext); out['compatibility'] = comp
    # information sufficiency
    deaths = int(rct.deaths_total.sum()); out['rct_deaths'] = deaths
    for r in (MCID, MCID_SENS):
        D2 = 0.0 if dl['tau2'] == 0 else 1 - fe['se'] ** 2 / dl['se'] ** 2
        o = kb.ois_events(r, D2=D2)
        out[f'OIS_events_{r}'] = o; out[f'info_fraction_events_{r}'] = deaths / o
        out[f'info_fraction_fisher_{r}'] = (1 / dl['se'] ** 2) / kb.required_information(r)
    # crude and approximate person-time event rates
    er = []
    for _, r in pd.concat([rct, obs_all]).iterrows():
        fu = {'CORONA 2007': 32.8 / 12, 'GISSI-HF 2008': 3.9, 'Mozaffarian 2004': 1.3, 'Go 2006': 2.4}.get(r.source_id)
        er.append({'source_id': r.source_id, 'role': r.role, 'n': r.n_total, 'deaths': r.deaths_total,
                   'crude_proportion': r.deaths_total / r.n_total if pd.notna(r.deaths_total) else np.nan,
                   'followup_years_used': fu, 'followup_type': r.followup,
                   'approx_rate_per_100py': (100 * r.deaths_total / (r.n_total * fu)) if (fu and pd.notna(r.deaths_total)) else np.nan})
    er = pd.DataFrame(er); er.to_csv(os.path.join(RES, 'statins_event_rates_R1.csv'), index=False)
    rr = er[er.role == 'RCT']; ro = er[(er.role == 'OBS') & er.approx_rate_per_100py.notna()]
    out['crude_proportion_RCT'] = rr.deaths.sum() / rr.n.sum()
    out['approx_rate_RCT'] = 100 * rr.deaths.sum() / (rr.n * rr.followup_years_used).sum()
    out['approx_rate_OBS_available'] = 100 * ro.deaths.sum() / (ro.n * ro.followup_years_used).sum()
    out['approx_rate_ratio_RCT_over_OBS'] = out['approx_rate_RCT'] / out['approx_rate_OBS_available']
    out['legacy_crude_ratio_submitted'] = (728 + 657) / (5011 + 4574) / ((356 + 189 + 5765 + 16573 + 2890) / (1153 + 551 + 24598 + 54960 + 10510))
    out['tipping_alpha_975'] = tipping_alpha(yR, sR, ext, 0.975)
    out['tipping_alpha_95'] = tipping_alpha(yR, sR, ext, 0.95)
    dec, borrow = kb.kotha_decision(out['info_fraction_fisher_0.85'], relevance_adequate=False, compat_p=comp['p'])
    out['kotha_decision'] = dec; out['kotha_borrows'] = borrow
    t = tsa(yR, sR, out['OIS_events_0.85'], np.cumsum(rct.deaths_total.values), list(rct.source_id))
    t.to_csv(os.path.join(RES, 'statins_tsa_R1.csv'), index=False)
    # sensitivity: obs including Horwich; legacy obs data
    sens = []
    for label, d in [('primary obs set (5 estimates)', obs), ('incl. Horwich composite outcome', obs_all)]:
        e2 = kb.external_summary(np.log(d.hr.values), se_from_ci(d.hr_lo, d.hr_hi, d.ci_level).values, tau_prior=TAU_PRIOR)
        c2 = kb.compatibility(m0.moments()[0], v0, e2)
        m, cw, *_ = kb.robust_map(yR, sR, e2, w_vague=0.5, tau_prior=TAU_PRIOR); s = kb.summarise(m)
        sens.append({'obs_set': label, 'k': len(d), 'ext_HR': ex(e2['m_E']), 'compat_z': c2['z'], 'compat_p': c2['p'],
                     'rMAP_HR': ex(s['median']), 'rMAP_lo': ex(s['lo']), 'rMAP_hi': ex(s['hi']), 'rMAP_P_lt_1': s['p_lt_1.00'], 'rMAP_weight_informative': float(cw[0])})
    pd.DataFrame(sens).to_csv(os.path.join(RES, 'statins_obs_set_sensitivity_R1.csv'), index=False)
    tabCE, vCE, mCE = method_table(yR, sR, ext, 'statins', tau_prior=('zero', 0))
    compCE = kb.compatibility(mCE.moments()[0], vCE, ext); out['compatibility_commoneffect'] = compCE
    out['compatibility_meanbased_RE'] = kb.compatibility(m0.moments()[0], v0, dict(ext, T2_E=0.0))
    out['compatibility_meanbased_CE'] = kb.compatibility(mCE.moments()[0], vCE, dict(ext, T2_E=0.0))
    out['kotha_decision_commoneffect'] = kb.kotha_decision(out['info_fraction_fisher_0.85'], False, compCE['p'])[0]
    out['kotha_decision_relevance_adequate'] = kb.kotha_decision(out['info_fraction_fisher_0.85'], True, comp['p'])[0]
    pd.concat([tab, tabCE]).to_csv(os.path.join(RES, 'statins_borrowing_methods_R1.csv'), index=False)
    return out


def magnesium():
    li = pd.read_csv(os.path.join(D, 'magnesium_li2007_R1.csv')).sort_values(['year', 'id']).reset_index(drop=True)
    y, s = log_or(li.e_treat, li.n_treat, li.e_ctrl, li.n_ctrl)
    li['log_or'] = y; li['se'] = s; li['ctrl_risk'] = li.e_ctrl / li.n_ctrl
    out = {'case': 'magnesium'}
    sets = {'Li2007 all 22 (primary)': np.ones(len(li), bool),
            'Li2007 without MAGIC': (li.study != 'MAGIC').values,
            'Small trials only (<5000)': (~li.large_trial).values,
            'Large trials only (ISIS-4, MAGIC)': li.large_trial.values,
            'Pre-ISIS-4 (published <1995)': (li.year < 1995).values}
    meta = []
    for k, m in sets.items():
        fe = kb.fixed_effect(y[m], s[m]); dl = kb.dersimonian_laird(y[m], s[m]) if m.sum() > 1 else fe
        b, *_ = kb.rct_only(y[m], s[m], tau_prior=TAU_PRIOR); bs = kb.summarise(b)
        meta.append({'set': k, 'k': int(m.sum()), 'events': int(li.e_treat[m].sum() + li.e_ctrl[m].sum()),
                     'FE_OR': ex(fe['est']), 'FE_lo': ex(fe['lo']), 'FE_hi': ex(fe['hi']), 'FE_p': fe['p'],
                     'DL_OR': ex(dl['est']), 'DL_lo': ex(dl['lo']), 'DL_hi': ex(dl['hi']), 'DL_p': dl['p'],
                     'I2': dl.get('I2', 0.0), 'Q_p': dl.get('Q_p', np.nan), 'tau2_DL': dl.get('tau2', 0.0),
                     'Bayes_OR': ex(bs['median']), 'Bayes_lo': ex(bs['lo']), 'Bayes_hi': ex(bs['hi']), 'Bayes_P_lt_1': bs['p_lt_1.00']})
    meta = pd.DataFrame(meta); meta.to_csv(os.path.join(RES, 'magnesium_meta_R1.csv'), index=False)
    # legacy submitted 12-trial set and Egger 2001 for audit trail
    trail = []
    for label, f in [('Submitted 12-trial CSV', os.path.join(os.path.dirname(R1), 'data', 'magnesium_ami.csv')),
                     ('Egger 2001 (16 trials, pre-MAGIC)', os.path.join(D, 'magnesium_egger2001_R1.csv')),
                     ('Li 2007 (22 trials incl. MAGIC)', os.path.join(D, 'magnesium_li2007_R1.csv'))]:
        d = pd.read_csv(f); yy, ss = log_or(d.e_treat, d.n_treat, d.e_ctrl, d.n_ctrl)
        fe = kb.fixed_effect(yy, ss); dl = kb.dersimonian_laird(yy, ss)
        trail.append({'dataset': label, 'k': len(d), 'FE_OR': ex(fe['est']), 'FE_lo': ex(fe['lo']), 'FE_hi': ex(fe['hi']), 'FE_p': fe['p'],
                      'DL_OR': ex(dl['est']), 'DL_lo': ex(dl['lo']), 'DL_hi': ex(dl['hi']), 'DL_p': dl['p'], 'I2': dl['I2']})
    pd.DataFrame(trail).to_csv(os.path.join(RES, 'magnesium_inclusion_audit_trail_R1.csv'), index=False)
    # exploratory aggregate meta-regressions (no causal interpretation)
    import numpy.linalg as la
    mr = []
    for name, x in [('log control risk', np.log(li.ctrl_risk.clip(lower=0.5 / li.n_ctrl))),
                    ('SE (small-study / Egger-type)', s), ('publication year >=1995', (li.year >= 1995).astype(float)),
                    ('large trial (N>=5000)', li.large_trial.astype(float))]:
        X = np.column_stack([np.ones(len(y)), x]); W = np.diag(1 / s ** 2)
        beta = la.solve(X.T @ W @ X, X.T @ W @ y); cov = la.inv(X.T @ W @ X)
        resid = y - X @ beta; phi = float(resid @ W @ resid / (len(y) - 2))
        se_b = np.sqrt(np.diag(cov) * max(phi, 1.0))
        mr.append({'covariate': name, 'slope': beta[1], 'se': se_b[1], 'p': 2 * stats.t.sf(abs(beta[1] / se_b[1]), len(y) - 2),
                   'method': 'inverse-variance weighted regression, multiplicative dispersion'})
    pd.DataFrame(mr).to_csv(os.path.join(RES, 'magnesium_metaregression_exploratory_R1.csv'), index=False)
    # information sufficiency (OIS heterogeneity-adjusted D2)
    fe = kb.fixed_effect(y, s); dl = kb.dersimonian_laird(y, s)
    D2 = 1 - fe['se'] ** 2 / dl['se'] ** 2
    events = int(li.e_treat.sum() + li.e_ctrl.sum())
    for r in (MCID, MCID_SENS):
        out[f'OIS_events_unadj_{r}'] = kb.ois_events(r); out[f'OIS_events_D2adj_{r}'] = kb.ois_events(r, D2=D2)
        out[f'info_fraction_D2adj_{r}'] = events / out[f'OIS_events_D2adj_{r}']
    out['D2'] = D2; out['events'] = events
    # TSA (cumulative by year, primary set)
    t = tsa(y, s, out['OIS_events_D2adj_0.85'], np.cumsum((li.e_treat + li.e_ctrl).values), list(li.study + ' ' + li.year.astype(str)))
    t.to_csv(os.path.join(RES, 'magnesium_tsa_R1.csv'), index=False)
    # counterfactual information at MCID: power of a trial of the large-trial size under control risks
    N = int((li.n_treat + li.n_ctrl)[li.study == 'ISIS-4'].iloc[0])
    cf = []
    risks = {'ISIS-4 control risk': float(li.ctrl_risk[li.study == 'ISIS-4'].iloc[0]),
             'MAGIC control risk (high-risk population)': float(li.ctrl_risk[li.study == 'MAGIC'].iloc[0]),
             'Pooled small-trial control risk': float(li.e_ctrl[~li.large_trial].sum() / li.n_ctrl[~li.large_trial].sum())}
    for lab, p in risks.items():
        for N_ in (N, int((li.n_treat + li.n_ctrl)[li.study == 'MAGIC'].iloc[0])):
            for r in (MCID, MCID_SENS):
                pt = p * r / (1 - p + p * r); Dexp = N_ / 2 * (p + pt)
                se_ = np.sqrt(2 / (N_ / 2) * 0 + 1 / (N_ / 2 * p) + 1 / (N_ / 2 * (1 - p)) + 1 / (N_ / 2 * pt) + 1 / (N_ / 2 * (1 - pt)))
                pw = stats.norm.cdf(abs(np.log(r)) / se_ - kb.Z975)
                cf.append({'scenario': lab, 'control_risk': p, 'N': N_, 'true_OR': r, 'expected_events': Dexp, 'se_logOR': se_, 'power': pw})
    pd.DataFrame(cf).to_csv(os.path.join(RES, 'magnesium_counterfactual_information_R1.csv'), index=False)
    # borrowing illustration: external = small trials, target = large-trial evidence (all RCTs; not observational)
    big = li.large_trial.values
    ext = kb.external_summary(y[~big], s[~big], tau_prior=TAU_PRIOR)
    tab, v0, m0 = method_table(y[big], s[big], ext, 'magnesium (external = small RCTs)')
    comp = kb.compatibility(m0.moments()[0], v0, ext)
    out['external_summary'] = ext; out['compatibility'] = comp
    out['tipping_alpha_975'] = tipping_alpha(y[big], s[big], ext, 0.975)
    out['tipping_alpha_95'] = tipping_alpha(y[big], s[big], ext, 0.95)
    infofrac_big = (1 / kb.fixed_effect(y[big], s[big])['se'] ** 2) / kb.required_information(MCID)
    out['info_fraction_fisher_large_trials_0.85'] = infofrac_big
    dec, borrow = kb.kotha_decision(infofrac_big, relevance_adequate=True, compat_p=comp['p'])
    out['kotha_decision'] = dec; out['kotha_borrows'] = borrow
    tabCE, vCE, mCE = method_table(y[big], s[big], ext, 'magnesium (external = small RCTs)', tau_prior=('zero', 0))
    compCE = kb.compatibility(mCE.moments()[0], vCE, ext); out['compatibility_commoneffect'] = compCE
    out['compatibility_meanbased_RE'] = kb.compatibility(m0.moments()[0], v0, dict(ext, T2_E=0.0))
    out['compatibility_meanbased_CE'] = kb.compatibility(mCE.moments()[0], vCE, dict(ext, T2_E=0.0))
    out['kotha_decision_commoneffect'] = kb.kotha_decision(infofrac_big, True, compCE['p'])[0]
    pd.concat([tab, tabCE]).to_csv(os.path.join(RES, 'magnesium_borrowing_methods_R1.csv'), index=False)
    li.to_csv(os.path.join(RES, 'magnesium_study_level_R1.csv'), index=False)
    return out


if __name__ == '__main__':
    res = {'statins': statins(), 'magnesium': magnesium(), 'settings': {'MCID': MCID, 'MCID_sens': MCID_SENS, 'tau_prior': TAU_PRIOR}}
    def conv(o):
        if isinstance(o, (np.floating, np.integer)): return o.item()
        if isinstance(o, np.bool_): return bool(o)
        if isinstance(o, np.ndarray): return o.tolist()
        raise TypeError(type(o))
    json.dump(res, open(os.path.join(RES, 'empirical_results_R1.json'), 'w'), indent=1, default=conv)
    print(json.dumps(res, indent=1, default=conv))
