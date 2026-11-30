# KOTHA Gate 3 — Claim–evidence audit

Every numerical value in the manuscript, response and cover letter is injected from `R1/results/numerical_ledger_R1.json` (836 entries; regeneration byte-identical, `audit_docs_R1.py`). The table lists each substantive claim of the revised abstract/results/discussion with its evidence.

| Claim (MS section) | Evidence | Source of number | Verdict |
|---|---|---|---|
| KOTHA is a workflow, not a new estimator; robust MAP is used when borrowing (Abstract, 2.2–2.3) | Code: `kotha_borrow.kotha_decision` only selects between `rct_only` and `robust_map` outputs | code | Supported |
| Statin trials contain 2,788 deaths after correcting one-arm counting (Abstract, 3.2) | PubMed abstracts CORONA (728/759) and GISSI-HF (657/644) | `data/derived`, ledger `st_deaths` | Supported (CORONA arm N provisional) |
| Original ratio 0.51 withdrawn; corrected exploratory ratio 0.62 is not an effect estimate (3.2) | `empirical_R1.py` 106–109: deaths/(N × follow-up) | ledger `st_rate_*` | Supported |
| Statin benefit only if observational studies get ≥ 91% of trial weight (Abstract, 3.2) | Tipping point under RE model, P(benefit) > 0.975 | ledger `st_tip975` = 0.91 | Supported |
| Magnesium: 22 trials incl. MAGIC, 5,894 deaths; no borrowing (3.1) | `metadat::dat.li2007`; MAGIC Lancet 2002 | ledger `mg_*` | Supported |
| Fixed discount type I error up to 0.851; robust MAP 0.107; KOTHA no better (Abstract, 3.3) | 48 main scenarios × 1,000; rejection = P(benefit) > 0.975 | TableR1_3c | Supported; 0.107 is one-sided protocol metric (two-sided CrI exclusion gives 0.112 for KOTHA in scenario 34 — see simulation audit) |
| Automated rule borrowed in 76% of invalid main replications (3.3) | KOTHA predictive, main set | ledger `k_main_kp_invalid_pborrow` = 0.760 | Supported (main set only; 0.387 underserved) |
| CE RCT-only achieves much of the power gain; coverage down to 0.421 (3.3) | Post hoc comparator, same data | Supp. S8–S9 | Supported; labelled post hoc |
| Aggregate data cannot identify effect in excluded patients when Δ ≠ 0 and b ≠ 0 (2.1, 3.4) | Two-world construction: identical datasets, target gap 0.25; sum of abs. biases ≥ 0.25 for every method | `two_worlds_R1.json`, Supp. S10 | Supported (mathematical, for trials that exclude U) |
| Stage C reduced harmful borrowing 0.564 → 0.039 but beneficial 0.764 → 0.488; net benefit not established (Abstract, 3.5) | 72 scen. × 1,000, protocol committed before run (commit 5c82bac5e) | `stagec_summary_R1.json`, Table 4, Fig 6 | Supported; guard (≥ 0.5) not met and stated |
| Robust MAP helped in 12 and harmed in 4 valid Stage C scenarios (4.3) | Prespecified verdicts | Supp. S12 | Supported |
| Worked design: 1,189 deaths in U; external evidence replaces ≤ 270 events (3.6) | Closed-form formulas | `design_prospective_R1.json`, Supp. S15–S16 | Supported; illustrative |
| Borrowing is a positive objective when external evidence is valid (4.3) | Stage C valid scenarios, robust MAP RMSE 0.096 vs RCT-only 0.199 (matched, 200/arm) | Fig 6B | Supported, conditional on validity which is not identifiable from data |

Claims removed: "correct structural information loss", "counterfactual power simulation", any superiority of KOTHA over robust MAP, any single optimal α.
