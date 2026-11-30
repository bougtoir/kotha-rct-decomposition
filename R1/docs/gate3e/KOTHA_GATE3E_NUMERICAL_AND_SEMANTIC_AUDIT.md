# KOTHA Gate 3E — Numerical and semantic audit

## Reproduction from source (recorded seeds)

| Check | Command / scope | Result |
|---|---|---|
| Confirmatory simulation | `simulation_R1.run(1000, only=[34])`, seed 20261122+34 | 8,000 rows; max abs diff vs `simulation_raw_R1.csv.gz` 1.1e-16 |
| Stage C simulation | `sim_stagec_R1.run()` on scenarios 0, 35, 71, seed 20261122+1000+s | 21,000 rows; max abs diff 4.4e-16; non-numeric columns identical |
| Stage C summary | `stagec_summary_R1.py` re-run on stored raw | all `TableG3_stagec_*.csv` and `stagec_summary_R1.json` byte-identical |
| Numerical ledger | `numerical_ledger_R1.py` after all Gate 3E edits | 836 entries, hash `a1de0c72cb8de559`, identical to Gate 3 |
| Manuscript build | `build_ms_R1.py` | 0 unresolved placeholders; all numbers in MS/RL/cover/supplement inserted from ledger |
| Tests | `pytest -q tests` | 6 passed |
| Raw data checksums | `sha256sum -c SHA256SUMS SHA256SUMS_GATE2B SHA256SUMS_GATE3` | all OK |

Full re-run of the 66- and 72-scenario grids was not repeated (analytical freeze); subset reproduction plus byte-identical summaries is the evidence.

## Cross-artifact numeric agreement

Abstract, Results, Table 3/4, captions, supplement, response and cover letter draw the same ledger keys (e.g. `sc_k0_harm` 0.564, `sc_kc_harm` 0.039, `sc_k0_ben` 0.764, `sc_kc_ben` 0.488, `sc_rc_ben` 0.628, `sc_rc_harm` 0.057, `sc_rc_t1` 0.001, `s_main_fpp_max_type1` 0.851, `dp_Dreq` 1,189). The cover letter contains no numeric literal. Remaining literals flagged by `audit_ms_R1.py` are section numbers, protocol constants (0.05, 0.10, 0.25, 0.5, 0.85, 0.975, 80%, 95%) and design inputs — none is a result.

Hard-coded caption text: Table 4 caption "72 scenarios, 1,000 replications" and Table 3 "48/18 scenarios" are protocol constants that match `sc_n_scen`, `sc_reps`, `sim_n_main`, `sim_n_und`; not ledger-linked (low risk).

## Semantic audit

| Item | Finding |
|---|---|
| Rejection / type I error | `p_benefit > 0.975` (one-sided posterior), null target only. 0.107 = protocol metric; 0.112 = two-sided CrI exclusion (not reported). Confirmed by re-run. |
| Coverage | 95% equal-tailed CrI contains target effect |
| RMSE MCSE | delta-method `sd(err²)/(2·RMSE·√n)`; max 0.007 |
| Harm/benefit verdicts | harm includes absolute coverage < 0.90, so scenario-level "harms" can be shared with RCT-only under nonidentification (all 16 KOTHA+Stage C invalid "harms"). Now disclosed in Section 3.5. |
| "Harmful/beneficial borrowing" | frequencies over 56,000 / 16,000 replications labelled by DGM validity; not an outcome. Clarified in Section 3.5. |
| Stage C inputs | noisy NCO aggregate + reported case-mix shares only; no `obs_bias`, `delta`, `valid` in decision (`sim_stagec_R1.py::stage_c`) |
| Comparator fairness | all methods fitted to identical generated datasets per replication; robust MAP + Stage C uses the same screen as KOTHA with Stage C |
| HR/OR/RR | statins on log HR; magnesium on log OR; crude RR/OR only in scale audit; not mixed |
| Optimal α | closed form \(\alpha^*=V_E/(V_E+\beta^2)\) for normal summaries: from minimizing MSE of \((y_R/V_R+\alpha y_E/V_E)/(1/V_R+\alpha/V_E)\) with bias \(\beta\) of \(y_E\); optimal pooled weight \(\lambda^*=V_R/(V_R+V_E+\beta^2)\) maps to \(\alpha^*\). Consistent with the design formula \(I_{ext}=a/(V_E+b_{max}^2)\). |
| Borrowable parameters | treatment effect (unbiasedness for target), baseline risk (prognostic comparability), prognostic associations (comparable measurement/case mix); only treatment effects borrowed for inference — added to 2.1 |
| Design illustration | labelled hypothetical, not validated (3.6 first sentence; Supp S15–S16 captions "illustrative") |
