# Gate 3G — CORONA primary-source audit

## Source
- Kjekshus J, et al. Rosuvastatin in older patients with systolic heart failure. N Engl J Med 2007;357:2248-61. DOI 10.1056/NEJMoa0706201; PMID 17984166.
- Author-supplied PDF `nejmoa0706201.pdf`, 14 pages, 233,889 bytes, SHA-256 `08a86961ca1d7fef5ed48a171cbce15ab9fd612b7bec30cdf42613a67a42efdd`.
- Stored at `R1/data/raw/fulltext_private/corona2007_nejm_nejmoa0706201.pdf` (git-ignored, persistent local storage, not redistributed). Recorded in `R1/data/raw/FULLTEXT_PRIVATE_MANIFEST.csv` (committed; metadata only).
- Page locators use journal page numbers (PDF p.1 = p.2248).

## Field-by-field verification

| Field | Primary report (locator) | KOTHA input (`data/statins_rct_R1.csv`, manuscript) | Result |
|---|---|---|---|
| Randomized | 5,011 (Results, p.2253) | n_total 5011 | MATCH |
| Arm sizes | 2,514 rosuvastatin, 2,497 placebo (p.2253; Table 1 header) | 2514/2497 in `code/scale_audit_R1.py` (scale audit only) | MATCH (previously secondary-verified, Lorgelly 2010) |
| Deaths, any cause | 728 rosuvastatin (11.6/100 patient-years) vs 759 placebo (12.2/100 patient-years) (Abstract p.2248; Table 2 p.2254; Results p.2256) | deaths_trt 728, deaths_ctl 759, total 1,487 | MATCH |
| HR (95% CI), P | 0.95 (0.86–1.05), P = 0.31 (same locators) | hr 0.95, 0.86–1.05, ci_level 0.95 | MATCH |
| Endpoint role | Death from any cause is a **secondary** outcome. Primary outcome = composite of CV death, nonfatal MI, nonfatal stroke: 692 vs 732, HR 0.92 (0.83–1.02), P = 0.12 (Methods p.2252; Abstract) | outcome "all-cause death" | MATCH; the composite is not used anywhere in KOTHA |
| Median follow-up | 32.8 months (p.2253); 6,290 vs 6,219 patient-years | "median 32.8 months" | MATCH |
| Analysis population | "All data were analyzed in the intention-to-treat population, which was defined as all patients who received a bottle of a study drug"; unadjusted Cox model (Statistical Analysis, p.2253). Table 2 footnote: vital status determined for all randomized patients; one placebo death excluded because its timing relative to study close was unknown. | estimate_type "randomised ITT" | LABEL REFINED (value unchanged) |

## Correction ledger

| Item | Old | Corrected | Source locator | Downstream dependencies | Decision |
|---|---|---|---|---|---|
| Source status | Abstract verified + secondary (Lorgelly 2010) for arm sizes | FULL-TEXT VERIFIED (primary); Lorgelly kept as concordant secondary check | as above | Table S1 status text; `ledger_pubmed` count 8 → 7 (status count, not an analysis value); supplement S2; MS 2.4 provenance sentence; Table S3 caption | Applied |
| estimate_type (`data/statins_verified_values_R1.csv`) | randomised ITT | modified ITT (all patients who received study drug), unadjusted Cox | p.2253 | Table S1 only | Applied (label only) |
| Endpoint description (MS 2.4) | "all-cause death, hazard ratio" | adds that death from any cause was a CORONA secondary outcome and that the composite primary outcome was not used | p.2248, p.2252 | none numeric | Applied |
| Pooled RCT estimand (MS 2.4) | not described | one sentence: CORONA unadjusted Cox in patients receiving drug vs GISSI-HF covariate-adjusted in all randomized patients (95.5% CI); different age, cause and follow-up; pooled estimate is a random-effects average of trial-level HRs for assigned treatment | CORONA p.2253; GISSI-HF abstract (`data/raw/pubmed/pmid_18757089.txt`: "We analysed all randomised patients ... adjusted hazard ratio [HR] 1.00 [95.5% CI 0.898-1.122]") | none numeric | Applied |
| Any numeric input | — | none | — | — | No rerun of analyses needed |

## Numerical consequence
- No input value changed. All analysis results are unchanged.
- Numerical ledger: 861 → 869 entries. The 8 new entries (`cor_*`) carry the CORONA source values into the supplement sentence (no hard-coded numbers). The only changed entry is `ledger_pubmed` (8 → 7), a count of abstract-verified sources.
- `results/scale_audit_R1.json`: only the status string changed.

## GISSI-HF
Not promoted: only the PubMed abstract was inspected. The adjusted-HR and all-randomized statements above are quoted from that abstract.

## Other sources
Anker (both cohorts), Go, Foody, Horwich and MAGIC remain at their previous status. Their PROVISIONAL fields (deaths/follow-up not in abstract) are not used in any analysis input other than as labelled in Table S1.
