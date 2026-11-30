# KOTHA Gate 3E — Source verification

Retrieval: 2026-11-22 (UTC). Raw files stored under `R1/data/raw/` with SHA-256 in `SHA256SUMS*` and provenance in `ACQUISITION_LEDGER_GATE3.csv`. Copyrighted publisher full texts were not stored or redistributed.

## CORONA (Kjekshus et al., NEJM 2007; PMID 17984166; doi 10.1056/NEJMoa0706201)

| Item | Value | Source and location | Status |
|---|---|---|---|
| N randomized | 5,011 | PubMed abstract (`data/raw/pubmed/`) | VERIFIED (abstract) |
| Deaths, rosuvastatin / placebo | 728 / 759 (1,487) | PubMed abstract | VERIFIED (abstract) |
| HR, all-cause death | 0.95 (95% CI 0.86–1.05) | PubMed abstract | VERIFIED (abstract) |
| Median follow-up | 32.8 months | PubMed abstract | VERIFIED (abstract) |
| Arm sizes | 2,514 rosuvastatin / 2,497 placebo | Lorgelly et al. 2010, Eur J Heart Fail 12:66–74 (CORONA investigators; PMID 20023047; PMCID PMC2796144; doi 10.1093/eurjhf/hfp172), Results para. 1 ("A total of 5011 patients were randomized … 2514 were assigned to receive rosuvastatin and 2497 to receive placebo") and Table 1 column headers | VERIFIED against an open-access secondary report by the trial investigators; primary NEJM full text not accessed (HTTP 403) |
| Event definition | all-cause death (secondary outcome of CORONA) | abstract | VERIFIED (abstract) |

Europe PMC XML: `data/raw/europepmc/PMC2796144_fullTextXML.xml`, 90,147 bytes, SHA-256 `2fea0fdd…f569b`, CC BY-NC 2.0 UK (article licence). The arm sizes were **not** inferred from total N; the two numbers sum to 5,011, consistent with the abstract.

Dependency map: the CORONA arm sizes enter **only** the consistent-scale audit (crude log RR / log OR; Supplementary Table S3, `scale_audit_R1.py`). The primary statin analyses use the published log HR and its CI and do not depend on arm sizes; the exploratory crude death rate uses total N × follow-up. Regenerating after the status change left every numerical-ledger value unchanged (836 entries, hash `a1de0c72cb8de559`).

Files changed: `scale_audit_R1.py` (status string), `source_ledger_R1.py` → `SOURCE_VERIFICATION_LEDGER_R1B.csv` (CORONA no longer PROVISIONAL; source cited), `supp_tables_R1.py` (Table S3 caption), `supplement_R1.md` (S1 text), manuscript Section 4.4 (cites Lorgelly 2010; reference added via Crossref record `crossref/lorgelly2010.json`).

## Other sources (unchanged from Gate 3; re-checked against stored files)

| Source | Status | Remaining dependency |
|---|---|---|
| GISSI-HF 2008 (PMID 18757089) | arm sizes 2,285/2,289, deaths 657/644, HR 1.00 (95.5% CI 0.898–1.122), 3.9 y: abstract | none |
| MAGIC 2002 (PMID 12401244) | 475/3,113 vs 472/3,100, OR 1.0 (0.9–1.2), 30-day: abstract; matches `metadat::dat.li2007` | none |
| Li 2007 (22 trials) | published dataset metadat 1.6-0; 20 small trials and ISIS-4 not checked against primary reports | labelled in Table S1 |
| Observational cohorts (Mozaffarian, Go, Foody, Anker ×2, Horwich) | abstract-level; some follow-up or deaths not in abstract → PROVISIONAL | sensitivity sets only; primary conclusion (no borrowing) unchanged |

25 of 31 ledger rows retain a PROVISIONAL or dataset-level qualifier (21 magnesium trials verified only against the dataset; 4 observational rows lacking follow-up or deaths in the abstract). This is a disclosed limitation (Section 4.4, Supplementary Section S1), not resolved.

## Author decision

Accept secondary-report verification of CORONA arm sizes, or supply the NEJM full text (page/table) for primary confirmation. Either choice leaves all reported numbers unchanged.
