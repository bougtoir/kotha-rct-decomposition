# Gate 3G — Numerical and semantic QC

## Reproduction (local)
- `python3 -m pytest -q tests`: 6 passed.
- Rebuilt: `source_ledger_R1.py` (30 rows), `scale_audit_R1.py`, `supp_tables_R1.py`, `numerical_ledger_R1.py`, `build_ms_R1.py` (cited 50, uncited 0), `pptx_R1.py`, `audit_ms_R1.py`, `audit_docs_R1.py` (ledger identical True; 49 figure/table labels, 0 missing, order sorted; 50 references, 50 DOIs).
- Numerical ledger regenerated twice: byte-identical (SHA-256 prefix `291aca4a0d47deea`, 869 entries).
- Simulations and empirical analyses were not rerun (no input changed). Figures: no file changed.
- Public clean-clone reproduction: NOT performed (public sync not authorized).

## Ledger diff vs Gate 3F (`1432d075`)
- Changed: `ledger_pubmed` 8 → 7 (CORONA moved from abstract-verified to full-text-verified).
- Added: `cor_n`, `cor_n1`, `cor_n0`, `cor_d1`, `cor_d0`, `cor_hr`, `cor_lo`, `cor_hi` (source values, used in Supplement S2).
- Analysis values changed: 0.

## Semantic checks against code
- Likelihood: normal approximation on log HR/log OR; random-effects synthesis with HalfNormal(0.5) τ prior, grid quadrature (`code/kotha_borrow.py`).
- Robust MAP: (1−w)N(m_E, V_E+T_E²) + wN(m_E, 2²), w = 0.5.
- Compatibility: prior-predictive conflict p-value; not described as evidence of exchangeability.
- Rejection metric: P(benefit) > 0.975 (0.107); 0.112 is the two-sided interval result and is labelled as not prespecified.
- α: \(\alpha^*=V_E/(V_E+\beta^2)\) is illustrative; β is not identified; no optimal α claimed.
- Event-rate ratio: all-cause deaths both arms / (N × follow-up); approximate and noncausal.
- Effect measures: statin HR (CORONA unadjusted, GISSI-HF adjusted 95.5% CI handled through `ci_level`), magnesium OR.
- Statin hierarchy: RCT-only primary; robust MAP sensitivity (unchanged).

## Single-author language
XML scan of all DOCX/PPTX deliverables (body, headers, footers, tables, captions, text boxes): residual we/our/us = **0** in manuscript, response, cover letter, title page, supplement, main tables, main figures.

## Formatting
Unchanged pipeline from Gate 3F: Times New Roman, 12 pt black body, 10 pt captions, native OMML, no manual character spacing, no Markdown remnants (audit_docs). Abstract unchanged (249 words).
