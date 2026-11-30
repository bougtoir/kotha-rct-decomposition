#!/usr/bin/env python3
"""Gate 2B study-level source-verification ledger (A-4). Full text was attempted for every primary source
on 2026-11-22: no open-access PMC/Europe PMC copy exists and publisher pages returned HTTP 403 to automated
access. Every value is therefore verified only at the level stated; values not verifiable from the stored
abstract or the secondary dataset are flagged PROVISIONAL."""
import os
import pandas as pd
R1 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(R1, 'data')
DOI = {'CORONA 2007': '10.1056/NEJMoa0706201', 'GISSI-HF 2008': '10.1016/S0140-6736(08)61240-4',
       'Mozaffarian 2004': '10.1016/j.amjcard.2004.01.039', 'Go 2006': '10.1001/jama.296.17.2105',
       'Foody 2006': '10.1161/CIRCULATIONAHA.105.591446', 'Anker 2006 (ELITE 2)': '10.1016/j.ijcard.2006.03.057',
       'Anker 2006 (5 centres)': '10.1016/j.ijcard.2006.03.057', 'Horwich 2004': '10.1016/j.jacc.2003.07.049',
       'MAGIC 2002': '10.1016/S0140-6736(02)11278-5'}
FT = 'full text not accessed (no OA copy; publisher HTTP 403, 2026-11-22)'


def fmt(x):
    return '' if pd.isna(x) else (str(int(x)) if float(x).is_integer() else str(x))


def main():
    rows = []
    for f in ['statins_rct_R1.csv', 'statins_obs_R1.csv']:
        for _, r in pd.read_csv(os.path.join(D, f)).iterrows():
            num = fmt(r.deaths_total)
            if r.source_id == 'CORONA 2007':
                den, den_status = '5011 (2514/2497)', ''
            else:
                den = fmt(r.n_total) + (f' ({fmt(r.n_trt)}/{fmt(r.n_ctl)})' if not pd.isna(r.n_trt) else '')
                den_status = ''
            missing = [k for k, v in {'deaths': r.deaths_total, 'follow-up': None if 'not stated' in str(r.followup) else 1}.items() if pd.isna(v) or v is None]
            status = 'VERIFIED against PubMed abstract; ' + FT
            if r.source_id == 'Mozaffarian 2004':
                status = ('FULL-TEXT VERIFIED against author-supplied publisher PDF (Am J Cardiol 2004;93:1124-1129; sha256 678fbb69...; '
                          'not redistributed): N 1,153, 134 statin users (93 baseline + 41 initiated), 413 deaths, 1.3-year mean follow-up (p.1124-1125); '
                          'time-varying as-treated exposure (p.1125); HR 0.52 (0.30-0.89) is the propensity-stratified estimate (p.1127); '
                          'competing estimands model 1 0.38, model 2 0.44 (Table 2, p.1127), PS-adjusted Cox 0.43 (p.1127) used in Gate 3F sensitivity only')
            if missing or den_status:
                status += '; PROVISIONAL: ' + ', '.join(([den_status] if den_status else []) + [m + ' not in abstract' for m in missing])
            if r.source_id == 'CORONA 2007':
                status = ('FULL-TEXT VERIFIED against author-supplied NEJM PDF (N Engl J Med 2007;357:2248-61; sha256 08a86961...; not redistributed): '
                          '5011 randomized, 2514 rosuvastatin / 2497 placebo (p.2253; Table 1); death from any cause (secondary outcome) 728 vs 759, '
                          'HR 0.95 (0.86-1.05), P=0.31 (p.2248; Table 2 p.2254; p.2256); median follow-up 32.8 months (p.2253); '
                          'modified ITT (all patients who received study drug), unadjusted Cox (p.2253); one placebo death excluded from the analysis (Table 2 footnote)')
                status += ('; arm sizes 2514 rosuvastatin / 2497 placebo VERIFIED against Lorgelly et al. 2010 (CORONA investigators), '
                           'Eur J Heart Fail 12:66-74, doi 10.1093/eurjhf/hfp172, Results para. 1 and Table 1 (data/raw/europepmc/PMC2796144_fullTextXML.xml); '
                           'consistent with the primary report')
            if r.get('primary_analysis', 'yes') == 'no':
                status += '; SENSITIVITY ONLY (' + str(r.exclusion_reason) + ')'
            rows.append({'study': r.source_id, 'role': r.role, 'case': 'statins', 'pmid': int(r.pmid), 'doi': DOI[r.source_id],
                         'source_location': f'PubMed abstract (data/raw/pubmed/{r.raw_file})', 'outcome': r.outcome,
                         'numerator_deaths': num, 'denominator': den, 'followup': r.followup,
                         'measure': f'HR {r.hr} ({r.hr_lo}-{r.hr_hi}), {int(round(r.ci_level*1000))/10}% CI; {r.estimate_type}',
                         'quote': r.quote_hr, 'status': status})
    li = pd.read_csv(os.path.join(D, 'magnesium_li2007_R1.csv'))
    for _, r in li.iterrows():
        magic = r.study.upper().startswith('MAGIC')
        label = 'MAGIC 2002 (Lancet; labelled "MAGIC 2000" in Li 2007 dataset)' if magic else f'{r.study} {r.year}'
        rows.append({'study': label, 'role': 'RCT', 'case': 'magnesium',
                     'pmid': 12401244 if magic else '', 'doi': DOI['MAGIC 2002'] if magic else '',
                     'source_location': 'Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran)' + ('; PubMed abstract pmid_12401244.txt' if magic else ''),
                     'outcome': 'all-cause mortality (Li 2007 definition)' + ('; 30-day' if magic else ''),
                     'numerator_deaths': f'{r.e_treat}/{r.e_ctrl}', 'denominator': f'{r.n_treat}/{r.n_ctrl}',
                     'followup': '30 days' if magic else 'as extracted by Li 2007', 'measure': 'arm-level counts -> log OR',
                     'quote': '475/3113 vs 472/3100 deaths' if magic else '',
                     'status': ('VERIFIED: counts match PubMed abstract and Li 2007 dataset; eligibility: included by Li 2007 (Cochrane inclusion criteria); ' + FT) if magic
                               else 'SECONDARY SOURCE: Cochrane extraction (Li 2007) not re-checked against primary report; PROVISIONAL at primary-report level'})
    out = pd.DataFrame(rows)
    out.to_csv(os.path.join(D, 'SOURCE_VERIFICATION_LEDGER_R1B.csv'), index=False)
    print(out.status.str.split(';').str[0].value_counts().to_string()); print(len(out), 'rows')


if __name__ == '__main__':
    main()
