# Gate 3F — Numerical diff and semantic QC

Baseline: Gate 3E commit `d4fd34923dd727ce83fc6eeb345087c9831ae230`, numerical ledger 836 entries, short hash `a1de0c72cb8de559`.

## 1. Ledger comparison (`results/numerical_ledger_R1.json`)

| Item | Gate 3E | Gate 3F |
|---|---:|---:|
| Entries | 836 | 861 |
| Short hash | a1de0c72cb8de559 | fec1423b60a44fe7 |
| Gate 3E entries with a changed value | — | **1** (`ledger_pubmed`) |
| Gate 3E entries removed | — | 0 |
| New entries | — | 25 (`mz_*`, Mozaffarian sensitivity) |

`ledger_pubmed` counts source rows whose status begins "VERIFIED" (abstract-level). It fell from 9 to 8 because the Mozaffarian row is now "FULL-TEXT VERIFIED". It is not printed in the manuscript, supplement, response or cover letter.

**Zero changes to any analysis result.** No estimate, interval, p-value, posterior probability, type I error, coverage, RMSE, borrowing frequency or design figure in the Gate 3E ledger changed.

## 2. File-level evidence

- `git status` on `results/`, `tables/`, `manuscript/figures/`, `data/raw/`: only `numerical_ledger_R1.json` modified and `gate3f_mozaffarian_sensitivity_R1.csv` added. Simulation and Stage C outputs unchanged (e.g. `stagec_summary_R1.json` SHA-256 `be0115b9…`, `stagec_raw_R1.csv.gz` `4f50599e…`, as in Gate 3E).
- Data files changed only in text: `statins_verified_values_R1.csv` and `statins_obs_R1.csv` (Mozaffarian `estimate_type` label), `SOURCE_VERIFICATION_LEDGER_R1B.csv` (Mozaffarian status).
- Primary row of the new sensitivity reproduces stored Gate 3E values exactly: robust MAP HR 0.9446, compatibility p 0.3471, tipping weight 0.91.
- `python3 -m pytest -q tests`: 6 passed. `audit_docs_R1.py`: ledger identical on regeneration, 49 figure/table labels cited in order, 50 references with 50 DOIs. `build_ms_R1.py`: 50 cited, 0 uncited.

## 3. Semantic QC of the Gate 3F changes

| Check | Result |
|---|---|
| Mozaffarian 0.52 described as propensity-*stratified* (not "adjusted") | MS 2.4, Supp S2, data label — consistent |
| 0.38 not described as model 2 | MS: "covariate-adjusted hazard ratios of 0.38 and 0.44" (models 1 and 2); Supp S2 names model 1 and model 2 explicitly |
| HR not treated as OR/RR | all four values labelled hazard ratios |
| Arm-specific deaths not derived from 413 | stated in Supp S2 |
| Statin exposure classified as observational | MS 2.4 "nonrandomized statin comparison within the PRAISE amlodipine trial" |
| Estimand mismatch stated; compatibility ≠ causal agreement | MS 2.4; response Comment 1 |
| RCT-only remains primary; robust MAP remains sensitivity | unchanged |
| Stage C: 72 scenarios, thresholds unchanged, guard failure (0.4895 < 0.5) retained, robust MAP + same screen comparator retained | no Stage C file changed; text in 2.6, 3.5, 4.1 unchanged |
| Design illustration labelled illustrative | unchanged |

## 4. Stage C verification status

Stage C was not re-run in Gate 3F because no Stage C input changed. Gate 3E reproduced scenarios 0, 35 and 71 from the recorded seeds (max abs difference 4.4×10⁻¹⁶) and the confirmatory scenario 34 (1.1×10⁻¹⁶); the stored outputs are byte-identical to Gate 3E.
