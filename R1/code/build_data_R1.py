#!/usr/bin/env python3
"""Build R1 analysis datasets from persisted raw sources and verify every transcribed value.

Magnesium: extracted programmatically from the CRAN package metadat 1.6-0 (dat.li2007 =
Li et al. 2007 Cochrane review CD002755; dat.egger2001 = Egger et al. 2001 Table 18.2).
Statins: values transcribed from PubMed abstracts (data/statins_verified_values_R1.csv);
each transcribed HR/event string is checked verbatim against the persisted abstract.
"""
import io, os, re, sys, tarfile, hashlib
import pandas as pd
import pyreadr

R1 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(R1, 'data', 'raw')
OUT = os.path.join(R1, 'data')
LEGACY = os.path.join(os.path.dirname(R1), 'data')


def _read_rda_from_tar(tar_path, member):
    with tarfile.open(tar_path) as tf:
        data = tf.extractfile(member).read()
    tmp = os.path.join(OUT, '_tmp.rda')
    with open(tmp, 'wb') as fh:
        fh.write(data)
    df = list(pyreadr.read_r(tmp).values())[0]
    os.remove(tmp)
    return df


def _norm(s):
    return re.sub(r'\s+', ' ', s)


def verify_statins():
    df = pd.read_csv(os.path.join(OUT, 'statins_verified_values_R1.csv'))
    rows = []
    for _, r in df.iterrows():
        txt = _norm(open(os.path.join(RAW, 'pubmed', r['raw_file'])).read())
        for col in ['quote_hr', 'quote_events']:
            q = r[col]
            if isinstance(q, str) and q:
                ok = _norm(q) in txt
                rows.append({'source_id': r['source_id'], 'field': col, 'quote': q, 'found_in_raw': ok})
                if not ok:
                    raise SystemExit(f'VERIFICATION FAILED: {r["source_id"]} {col}: {q}')
    pd.DataFrame(rows).to_csv(os.path.join(OUT, 'statins_quote_verification_R1.csv'), index=False)
    for _, r in df.iterrows():
        if pd.notna(r['deaths_trt']) and pd.notna(r['deaths_ctl']):
            assert r['deaths_trt'] + r['deaths_ctl'] == r['deaths_total'], r['source_id']
        if pd.notna(r['n_trt']) and pd.notna(r['n_ctl']):
            assert r['n_trt'] + r['n_ctl'] == r['n_total'], r['source_id']
    rct = df[df.role == 'RCT'].copy()
    obs = df[df.role == 'OBS'].copy()
    rct.to_csv(os.path.join(OUT, 'statins_rct_R1.csv'), index=False)
    obs.to_csv(os.path.join(OUT, 'statins_obs_R1.csv'), index=False)
    return rct, obs


def build_magnesium():
    tar = os.path.join(RAW, 'cran', 'metadat_1.6-0.tar.gz')
    li = _read_rda_from_tar(tar, 'metadat/data/dat.li2007.rda')
    eg = _read_rda_from_tar(tar, 'metadat/data/dat.egger2001.rda')
    for d, src in [(li, 'Li 2007 Cochrane CD002755 via metadat::dat.li2007'),
                   (eg, 'Egger, Davey Smith & Altman 2001 Table 18.2 via metadat::dat.egger2001')]:
        d['source'] = src
    li = li.rename(columns={'ai': 'e_treat', 'n1i': 'n_treat', 'ci': 'e_ctrl', 'n2i': 'n_ctrl'})
    eg = eg.rename(columns={'ai': 'e_treat', 'n1i': 'n_treat', 'ci': 'e_ctrl', 'n2i': 'n_ctrl'})
    for d in (li, eg):
        for c in ['id', 'year', 'e_treat', 'n_treat', 'e_ctrl', 'n_ctrl']:
            d[c] = d[c].astype(int)
    li['publication_note'] = ''
    li.loc[li.study == 'MAGIC', 'publication_note'] = 'Primary report Lancet 2002;360:1189-96 (PMID 12401244); dataset lists 2000'
    li['large_trial'] = (li.n_treat + li.n_ctrl) >= 5000
    li.to_csv(os.path.join(OUT, 'magnesium_li2007_R1.csv'), index=False)
    eg.to_csv(os.path.join(OUT, 'magnesium_egger2001_R1.csv'), index=False)
    # MAGIC verification against primary abstract
    txt = _norm(open(os.path.join(RAW, 'pubmed', 'pmid_12401244.txt')).read())
    m = li[li.study == 'MAGIC'].iloc[0]
    assert '475 (15.3%) patients in the magnesium group and 472' in txt
    assert '6213 patients' in txt and m.n_treat + m.n_ctrl == 6213 and m.e_treat == 475 and m.e_ctrl == 472
    # Legacy (submitted) dataset vs Li 2007: discrepancy table
    leg = pd.read_csv(os.path.join(LEGACY, 'magnesium_ami.csv'))
    rows = []
    for _, r in leg.iterrows():
        name = r['study'].rsplit(' ', 1)[0].replace('LIMIT-2', 'Woods').replace('Schechter', 'Shechter')
        yr = int(r['year'])
        cand = li[(li.study == name) & (li.year == yr)]
        if cand.empty:
            cand = li[li.study == name]
        if len(cand) > 1:
            cand = cand.iloc[[0]]
        if cand.empty:
            rows.append({'legacy_study': r['study'], 'li2007_match': 'none'})
            continue
        c = cand.iloc[0]
        rows.append({'legacy_study': r['study'], 'li2007_match': f"{c.study} {c.year}",
                     'legacy_counts': f"{r.e_treat}/{r.n_treat} vs {r.e_ctrl}/{r.n_ctrl}",
                     'li2007_counts': f"{c.e_treat}/{c.n_treat} vs {c.e_ctrl}/{c.n_ctrl}",
                     'identical': (r.e_treat, r.n_treat, r.e_ctrl, r.n_ctrl) == (c.e_treat, c.n_treat, c.e_ctrl, c.n_ctrl)})
    pd.DataFrame(rows).to_csv(os.path.join(OUT, 'magnesium_legacy_vs_li2007_R1.csv'), index=False)
    return li, eg


def legacy_statin_discrepancies():
    leg = pd.concat([pd.read_csv(os.path.join(LEGACY, 'statins_hf_rct.csv')),
                     pd.read_csv(os.path.join(LEGACY, 'statins_hf_obs.csv'))])
    new = pd.read_csv(os.path.join(OUT, 'statins_verified_values_R1.csv'))
    rows = []
    for _, r in leg.iterrows():
        key = r['study'].split(' ')[0]
        n = new[new.source_id.str.startswith(key)]
        rows.append({'legacy_study': r['study'], 'legacy_HR': f"{r.HR} ({r.HR_lo}-{r.HR_hi})", 'legacy_N': r.N,
                     'legacy_events': r.events,
                     'verified': '; '.join(f"{x.source_id}: HR {x.hr} ({x.hr_lo}-{x.hr_hi}), N {x.n_total}, deaths {x.deaths_total if pd.notna(x.deaths_total) else 'NR'}" for _, x in n.iterrows())})
    pd.DataFrame(rows).to_csv(os.path.join(OUT, 'statins_legacy_vs_verified_R1.csv'), index=False)


if __name__ == '__main__':
    verify_statins()
    build_magnesium()
    legacy_statin_discrepancies()
    for f in sorted(os.listdir(OUT)):
        p = os.path.join(OUT, f)
        if os.path.isfile(p):
            print(f, hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16])
