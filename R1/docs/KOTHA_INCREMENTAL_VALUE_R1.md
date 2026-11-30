# KOTHA R1 — Incremental Value Relative to Existing Methods (AE2, AE4)

## 1. What is not new
- Every estimator used is an established method: power priors (Ibrahim & Chen 2000), normalised power priors, robust MAP (Schmidli et al. 2014), and OIS/TSA.
- KOTHA proposes **no new estimator**.
- In the confirmatory simulation, KOTHA-guided estimation performs essentially like robust MAP (Simulation Results §1, finding 4). **No superiority claim is made.**

## 2. What KOTHA adds (claims supported in R1)

| Claimed contribution | Evidence in R1 | Existing practice it complements |
|---|---|---|
| Separates *information sufficiency* (vs a prespecified clinically relevant effect) from *population relevance* and from *borrowing validity* | Statins: information adequate (2.35) but relevance questionable. Mg: both adequate, and MAGIC directly randomised the under-represented stratum | OIS/TSA treats information only. GRADE indirectness treats relevance qualitatively. Borrowing methods treat compatibility only |
| Treats statistical non-conflict as **insufficient** for borrowing, and adds a design-based credibility stage | Statins: predictive conflict p = 0.35, mean-based common-effect p = 0.014. Simulation: the conflict test misses 60–76% of invalid-borrowing replications | Robust MAP is often applied with statistical conflict control only |
| Makes the borrowing decision prespecified and the cost of borrowing explicit: tipping-point α, robust-MAP weight, fixed-α grid | Statin tipping α = 0.91 for P(benefit) ≥ 0.975. Mg α = 0.77. The conclusion requires borrowing ≥ 77–91% of external information | Sensitivity analyses usually report a few α values without a decision threshold |
| Identifies the case in which no aggregate-data method identifies the target effect (excluded population + effect modification) and redirects to trial design | Simulation U-c. Clinical Application R1 (events, N and subgroup power by baseline risk) | Not addressed by borrowing methods |
| Links the decision to GRADE terminology (indirectness, imprecision) instead of re-rating certainty | Module H redefined (Estimand doc §4) | GRADE |

## 3. Bottom line for the manuscript
- The contribution is a **prespecified decision and reporting workflow** for questions about under-represented populations. It sits on top of established borrowing estimators, with robust MAP as the default.
- Its demonstrated value is protective: it avoids the large type I error inflation of fixed-α borrowing and separates questions that the submitted version conflated. It is not a gain in power over robust MAP.
- Both empirical case studies end with **no borrowing** (Mg: B1; statins: design-based non-credibility, pending author decision A-1). The demonstrated benefit is therefore "avoiding a misleading positive conclusion", not "recovering a hidden effect".
