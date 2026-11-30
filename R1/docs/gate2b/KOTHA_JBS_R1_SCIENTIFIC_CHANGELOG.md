# KOTHA JBS R1: scientific changelog (original submission → R1)

All numbers below come from `results/numerical_ledger_R1.json`; see KOTHA_JBS_R1_NUMERICAL_AUDIT.md.

## Claim and framing

| Item | Original submission | R1 |
|---|---|---|
| Title | "The KOTHA Framework: A Simulation Study of Power-Prior Integration to Correct Structural Information Loss in RCT Meta-Analyses" | "When Should Observational Evidence Be Borrowed for Populations Underrepresented in Randomized Trials? A Decision Framework and Simulation Study" |
| Central claim | Borrowing observational evidence corrects structural information loss | Withdrawn. Borrowing is a reported judgement; KOTHA is a decision and reporting workflow, not an estimator |
| Relation to existing methods | Not compared | Compared with RCT-only, fixed and normalized power priors, always-borrow and robust MAP; no superiority over robust MAP |
| Terminology | Module letters, coined terms | Six plainly named stages (A–F) |

## Data corrections

| Item | Original | R1 |
|---|---|---|
| Statin RCT deaths | 1,385 (rosuvastatin arms only) | 2,788 (both arms; CORONA 728/759, GISSI-HF 657/644) |
| RCT/observational event-rate ratio | 0.51 (headline result) | Withdrawn; exploratory person-time ratio about 0.62, not causal |
| Statin observational inputs | Did not match sources | Re-extracted adjusted HRs from PubMed abstracts; Horwich 2004 sensitivity only (composite outcome) |
| Magnesium trials | MAGIC omitted | Li 2007 Cochrane set, 22 trials including MAGIC (n = 6,213; null) |

## Methods

| Item | Original | R1 |
|---|---|---|
| Borrowing implementation | Variance-inflated DerSimonian–Laird, described as power prior | One engine (`code/kotha_borrow.py`) for all methods, used in examples and simulation |
| Primary borrowing method | Fixed α | Robust MAP (w = 0.5) when the workflow allows borrowing; fixed α only as tipping-point sensitivity |
| Statin primary analysis | Borrowed | RCT-only (author decision A-1a); robust MAP sensitivity |
| Prior-data conflict | Not formalized | Predictive conflict test, explicitly not evidence of exchangeability; design-based credibility judgement (Stage C) |
| Scale | Not addressed | Statin HR throughout; RR/OR audit for RCT-only; no HR↔OR conversion |
| Simulation | No type I error, no protocol | ADEMP protocol committed before the run; 66 scenarios × 1,000 reps; bias, empirical SE, RMSE, coverage, width, type I error, power, MCSE; prespecified verdict rules |
| Comparator | — | Prespecified random-effects RCT-only; post hoc common-effect RCT-only as labelled sensitivity (same datasets, verified to <1e-9) |

## Results that changed the conclusions

- Neither example supports borrowing. Statins: benefit only with fixed weight ≥ 0.91 (RE); never in CE model. Magnesium: MAGIC directly randomized high-risk patients and was null.
- Simulation: fixed α = 0.3 type I error up to 0.851; always-borrow 1.000; robust MAP 0.107; KOTHA 0.107. KOTHA did not improve on robust MAP (helped 29 vs 38 scenarios; harmed 10 vs 8).
- Much of the power gain of borrowing over RE RCT-only is matched by CE RCT-only, which itself under-covers under effect modification.
- With effect modification plus observational bias in an underrepresented stratum, no method recovered the stratum effect (RCT-only bias about +0.40).

## Reproducibility

- Raw sources persisted with acquisition ledgers and SHA-256 manifests (`data/raw`).
- Manuscript, tables, supplement, response and cover letter generated from Markdown sources and the numerical ledger (`code/build_ms_R1.py`).
- Original submission files unchanged.
