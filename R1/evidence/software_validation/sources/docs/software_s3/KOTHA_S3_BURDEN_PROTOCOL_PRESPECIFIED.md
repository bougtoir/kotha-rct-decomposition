# KOTHA S3 — Prespecified protocol (numerical validation and implementation-burden benchmark)

Written and committed 2026-11-22 (UTC 07:15) before any S3 measurement. Base: S2 HEAD 0954d8cc1ee8205c30f21494d8e1447cb80c6a71 (build commit fc5753d4b; engine SHA-256 7b7d07f4…a2e7ef). Validator: Devin (same agent family as the S2 implementer; the independence is procedural — separate code written without importing S2 routines — not personal). Nothing in this file may be changed after results are seen; any later deviation is recorded in a dated "Deviations" section of the analysis report.

## Part 1. Numerical validation (Gate S3-B)

### 1.1 References (none imports `kotha` or `kotha_borrow`)
- **REF-H (hand code):** a new Python script implementing the normal–normal random-effects model, HalfNormal(0.5) tau prior and each prior on mu (vague N(0,10²); fixed-alpha power prior N(m_E, V_E/alpha); normalised power prior with alpha ~ discrete U on 0.01..1.00; robust MAP (1−w)N(m_E, V_E+E[tau_E²]) + wN(m_E, 2²)) by adaptive numerical integration over tau on (0, ∞) (`scipy.integrate.quad`), with conjugate integration over mu. Quantiles by root finding on the exact mixture CDF.
- **REF-H401:** the same hand code evaluated on the same 401-point trapezoid tau grid on [0, 2] as the engine, to separate algorithm errors from grid error.
- **REF-BM:** R bayesmeta 3.5 (RCT-only and external random-effects posteriors).
- **REF-RB:** R RBesT 1.12.0 `mixnorm`/`postmix` for the robust MAP with tau = 0 RCT likelihood (as in S1/S2) — and new: robust MAP with tau > 0 compared against REF-H.
- **R1 outputs:** `results/empirical_results_R1.json`, `statins_borrowing_methods_R1.csv`, `magnesium_borrowing_methods_R1.csv`.

### 1.2 Cases
The 4 S2 fixtures (statins, magnesium, synthetic_credible, synthetic_not_credible) plus new validator-chosen cases:
N1 OR, k_R = 3, k_E = 4; N2 RR, k_R = 2, k_E = 1 (single external); N3 HR with very wide CIs (ratio CI spanning 0.2–5); N4 k_R = 1 RCT, strong external conflict; N5 extreme ratios (HR 0.05 and 20 rows mixed precision, SE given directly); N6 SE-input rows mixed with CI rows; N7 near-null with tipping alpha not reached. Invalid cases: NaN/Infinity tokens, boolean estimates, numeric strings, CI level 1, CI level 0.95 with lower = upper, duplicate labels, 51+ rows, unicode/RTL labels, 1.9 MB strings, oversized client field, tampered results (number edited and re-hashed; settings edited and re-hashed; engine hash edited and re-hashed; Stage C upgraded to credible and re-hashed).

### 1.3 Quantities and tolerances (fixed now)
| Comparison | Quantities (log scale unless stated) | Tolerance |
|---|---|---|
| Package (CPython) vs REF-H401 | posterior mean, SD, 2.5/50/97.5% quantiles, P(ratio<1, 0.9, 0.85, 0.8) for every method; m_E, V_E, E[tau_E²]; conflict z, p | abs ≤ 1e-8 |
| Package vs REF-H (continuous tau) | same | abs ≤ 1e-3 (grid-truncation allowance, as S1) — reported, and any exceedance reported as FAIL of the grid approximation, not hidden |
| Package vs REF-BM | RCT-only mean/SD/quantiles; external m_E, V_E | abs ≤ 1e-3 |
| Package vs REF-RB (tau = 0 robust MAP) | mean, SD, quantiles, posterior informative weight | abs ≤ 1e-4 |
| Pyodide (browser) vs R1 outputs, direct | every field present in both | abs ≤ 1e-9; tipping alpha exact |
| Pyodide vs CPython, all cases | every numeric leaf | abs ≤ 1e-10 |
| CLI vs API vs local runner vs browser vs web→local→web | every numeric leaf; input hash | identical (0) / equal |
| Tipping alpha | value on 0.01 grid; also bracket check: P at (alpha − 0.01) < threshold ≤ P at alpha | exact; bracket must hold |
| Displayed/exported numbers | every number in the HTML report and browser panel vs result JSON at the shown precision | exact after rounding |
Relative error is reported alongside but is not a pass criterion. Thresholds are not widened post hoc.

## Part 2. Implementation-burden benchmark (Gate S3-E)

### 2.1 Task (identical for all workflows)
Starting from the statin aggregate inputs (2 RCT, 4 observational HRs with CIs and source locators), produce a complete output set: (O1) RCT-only Bayesian RE posterior; (O2) external summary; (O3) prior-data conflict z/p; (O4) fixed-alpha power prior at 6 alphas; (O5) normalised power prior; (O6) robust MAP at 3 weights; (O7) tipping alpha at 2 thresholds; (O8) recorded target estimand; (O9) per-source provenance (DOI, locator, verification level); (O10) Stage C judgement with reasons, assessor, date, kept separate from O3; (O11) RCT-only shown first / labelled primary; (O12) exploratory label when Stage C not credible; (O13) machine-readable export; (O14) integrity hashes; (O15) human-readable report.

### 2.2 Workflows
W1 Existing tool, native features only (RBesT 1.12 + bayesmeta 3.5 R script written by the validator; feature-incomplete comparator, scored only for O1–O7 it can produce natively). W2 Manual KOTHA-equivalent (R script + hand-written CSV/JSON/HTML for O8–O15). W3 KOTHA browser. W4 KOTHA Python package (CLI). W5 browser job → local CLI → browser import.

### 2.3 Measures (engineering benchmarks, not human outcomes)
Per workflow, separately for initial setup and repeat use: setup steps; software to install; download bytes (initial); commands typed; manual code lines written (non-blank, non-comment); required user-entered fields; UI actions (clicks, file selections; scripted count from the Playwright driver); file handoffs; output completeness (count of O1–O15 produced, and O-items produced natively vs by extra manual code); compute wall time (median of 5 scripted repeats, after 1 warm-up); startup time; peak memory (RSS for CPython/R; JS heap for browser main thread, worker not measurable); failure recovery (behaviour when one input is invalid); mandatory human scientific decisions (count, listed — identical across workflows by construction).

### 2.4 Analysis and claim thresholds
Descriptive differences and ratios only; no p-values; no claims about user time, error rate, cognitive load or clinical outcome. A sentence of the form "the integrated workflow avoids writing N lines of code / N separate files" is eligible only if measured here with W2 as the feature-equivalent denominator. "No proportional increase in implementation burden" is eligible only if, for the feature-equivalent comparison (W2 vs W3/W4), the repeat-use manual code lines and commands are both ≤ those of W2 AND the initial setup steps are ≤ 2 × those of W1; otherwise it is reported as not supported. Human scientific decisions are reported as not reduced by any workflow. Sensitivity: results also reported with W2 code counted as reusable after first use (repeat-use lines = 0 except inputs), which is the definition least favourable to KOTHA.

### 2.5 Stop rules
Stop and report BLOCKED if: engine hash differs in any artefact; any numerical tolerance in Part 1 fails for a validated output; a tampered result is displayed as verified; analysis inputs or results appear in any network request. Benchmark failures (a workflow cannot finish) are recorded, not repaired by redefining the task.
