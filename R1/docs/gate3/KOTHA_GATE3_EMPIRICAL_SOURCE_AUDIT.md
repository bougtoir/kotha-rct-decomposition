# KOTHA Gate 3 — Empirical source audit

Ledgers: `R1/data/raw/ACQUISITION_LEDGER.csv`, `ACQUISITION_LEDGER_GATE2B.csv`, `ACQUISITION_LEDGER_GATE3.csv` (adds Crossref record for Lipsitch 2010), with SHA-256 manifests `SHA256SUMS*`. No raw file was overwritten or deleted.

| Source | Values used | Verified against | Status |
|---|---|---|---|
| CORONA 2007 (PMID 17984166) | 5,011 pts; deaths 728 / 759; HR 0.95 (0.86–1.05); median 32.8 mo | PubMed abstract | Deaths, HR, follow-up verified; **arm sizes provisional** (full text not accessible) |
| GISSI-HF 2008 (PMID 18757089) | 4,574 pts; deaths 657 / 644; HR 1.00 (95.5% CI 0.898–1.122); median 3.9 y | PubMed abstract | Verified (arm sizes in abstract) |
| Observational statin cohorts | adjusted HRs, N, deaths as in Supp. S1 | PubMed abstracts | Abstract-level; one composite-outcome cohort sensitivity only |
| Li 2007 magnesium (metadat::dat.li2007, v1.6-0) | 22 RCTs, 5,894 deaths | CRAN dataset (ledger) | Verified |
| MAGIC 2002 (PMID 12401244) | 475/3,113 vs 472/3,100; OR 1.0 (0.9–1.2) | PubMed abstract; dataset row cross-checked | Verified |

Scale: statins on log HR, magnesium on log OR; never pooled across scales; statin RCT-only checked on RR and OR scales (Supp. S4). Statin primary analysis RCT-only, robust MAP sensitivity (author decision A-1). MAGIC eligibility retained.

Unresolved: full-text table/page verification (author decision G3-5 pending); CORONA arm sizes provisional. Copyrighted abstract text and journal-instruction snapshots are excluded from the public mirror.

JBS instructions: live page `tandfonline.com/action/authorSubmission?show=instructions&journalCode=lbps20` returned HTTP 403 again on 2026-11-22; Taylor & Francis general author-services page reachable (HTTP 200). Formatting follows the 2022 archived JBS instructions plus T&F general guidance; re-check at submission.
