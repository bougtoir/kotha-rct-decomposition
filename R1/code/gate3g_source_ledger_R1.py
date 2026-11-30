#!/usr/bin/env python3
"""Gate 3G: map the source-verification ledger to FULL-TEXT / ABSTRACT / SECONDARY / UNVERIFIED categories."""
import os
import pandas as pd

R1 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
lg = pd.read_csv(os.path.join(R1, 'data', 'SOURCE_VERIFICATION_LEDGER_R1B.csv'))
DEP = {'CORONA 2007': 'primary statin RCT-only and all borrowing analyses (HR, CI); arm sizes only in scale audit (Table S3)',
       'GISSI-HF 2008': 'primary statin RCT-only and all borrowing analyses (HR, CI)',
       'Mozaffarian 2004': 'external summary for statin borrowing (sensitivity); event rate for prospective design illustration',
       'Horwich 2004': 'sensitivity analysis only (composite outcome)'}
rows = []
for _, r in lg.iterrows():
    st = str(r.status)
    if st.startswith('FULL-TEXT VERIFIED'):
        cat = 'FULL-TEXT VERIFIED'
        unv = ('none for the values used; Lorgelly 2010 secondary check of arm sizes retained' if r.study == 'CORONA 2007'
               else 'arm-specific deaths not reported (not derived)')
    elif st.startswith('SECONDARY SOURCE'):
        cat, unv = 'SECONDARY VERIFIED', 'primary trial report not re-checked'
    else:
        cat = 'ABSTRACT VERIFIED'
        unv = '; '.join(x.strip() for x in st.split(';') if 'PROVISIONAL' in x or 'not in abstract' in x) or 'full text not inspected'
        if r.study == 'CORONA 2007':
            cat = 'ABSTRACT VERIFIED (primary) + SECONDARY VERIFIED (arm sizes)'
            unv = 'primary NEJM full text not inspected'
    rows.append({'study': r.study, 'case': r.case, 'role': r.role, 'pmid': r.pmid, 'doi': r.doi, 'category': cat,
                 'evidence_pointer': r.source_location if cat == 'ABSTRACT VERIFIED' else st,
                 'values_used': f'{r.numerator_deaths} deaths; N {r.denominator}; {r.measure}', 'follow_up': r.followup,
                 'unverified_items': unv,
                 'downstream_dependency': DEP.get(r.study, 'magnesium meta-analysis (Li 2007 dataset)' if r.case == 'magnesium' else 'external summary for statin borrowing (sensitivity)')})
out = pd.DataFrame(rows)
out.to_csv(os.path.join(R1, 'docs', 'gate3g', 'KOTHA_GATE3G_PRIMARY_SOURCE_LEDGER.csv'), index=False)
print(out.category.value_counts().to_string())
