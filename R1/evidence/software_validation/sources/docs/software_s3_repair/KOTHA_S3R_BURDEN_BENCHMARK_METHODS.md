# KOTHA S3-R — Implementation-burden benchmark: methods and results

Protocol: `R1/docs/software_s3/KOTHA_S3_BURDEN_PROTOCOL_PRESPECIFIED.md` Part 2 (committed 2026-11-22 07:15 UTC, before any measurement). Not changed for S3-R. Run on the repaired clean clone (commit `2fe1c1a9e`), Linux VM (Ubuntu 22.04, 2 vCPU), 2026-11-22. Driver: `R1/kotha_pkg/tools/s3r_burden/measure_burden.py`. Raw: `evidence/burden/burden_raw.csv`, `measure.log`; generated scripts and outputs beside it. Table: `KOTHA_S3R_BURDEN_BENCHMARK.csv` (measured rows + DERIVED rows).

**These are engineering counts and machine timings. No human participants were involved. Nothing here supports claims about user time, usability, error rates, cognitive burden or clinical outcomes.**

## Workflows (task: statin aggregates, 2 RCT + 5 observational HRs, outputs O1–O15)
- **W1 existing tools**: validator-written R script using RBesT 1.12.0 + bayesmeta 3.5 native features only (20 non-blank lines; 19 counted). Produces O1, O2, O6 only; O6 is RBesT's MCMC gMAP with a tau = 0 RCT likelihood, so it is *not* numerically the KOTHA robust MAP.
- **W2 manual equivalent**: validator-written R script (58 counted lines) producing all O1–O15 by hand-written code (power priors, NPP, tipping α, JSON export, hashes, HTML report), with estimand and Stage C typed into a JSON file.
- **W3 browser KOTHA**: static bundle served locally; Playwright (Chrome) selects the job file, validates, runs, renders the report.
- **W4 local Python KOTHA**: `kotha run job.json --output … --report …`.
- **W5 Web → Local → Web**: browser exports the job; `kotha run`; browser imports the result and verifies it by recomputation (all 5 repeats `verified: True`).

## Results (repeat use, median of 5 after 1 warm-up)
| | W1 | W2 | W3 | W4 | W5 |
|---|---|---|---|---|---|
| Analysis code lines written | 19 | 58 | 0 | 0 | 0 |
| Commands typed | 1 | 1 | 0 | 1 | 1 |
| User-entered fields | 70 | 85 | 123 | 123 | 123 |
| Scripted UI actions | 0 | 0 | 5 | 0 | 4 |
| File handoffs | 1 | 2 | 1 | 1 | 2 |
| Outputs produced (of 15) | 3 | 15 | 15 | 15 | 15 |
| Wall time (s) | 11.97 | 8.43 | 0.47 | 0.84 | 1.43 |
| Peak RSS (MB) | 482 | 466 | n/m | 98 | n/m |
| Initial setup steps / software to install | 3 / 2 | 4 / 4 | 1 / 0 | 2 / 1 | 3 / 1 |

Browser first load (W3, local server, no compression): start-up 5.77 s; sum of `Content-Length` 68,951,709 bytes; main-thread JS heap 1.5 MB (Pyodide worker heap not measurable). Browser wall time is file selection → report shown, which excludes start-up.

## Protocol 2.4 claim checks
- Repeat-use code lines and commands of W3/W4 ≤ W2: **met** (0 vs 58 lines; 0–1 vs 1 commands).
- Initial setup of W3/W4 ≤ 2 × W1 (≤ 6): **met** (1 and 2).
- Sensitivity least favourable to KOTHA (W2 script reused, repeat lines = 0): still met, as ties.
- Therefore the protocol's sentence "no proportional increase in implementation burden" is **eligible** for this one task and one validator, *as an engineering statement*; "avoids writing 58 lines of analysis code relative to a validator-written feature-equivalent R script" is eligible with that denominator stated.

## Findings against KOTHA (reported, not hidden)
- **More user-entered fields**: 123 vs 85 (W2) and 70 (W1). The difference is mostly 35 per-source estimand fields (population, contrast, outcome, follow-up, estimand type × 7 rows) that KOTHA requires to raise `F_ESTIMAND_MISMATCH`; W2 did not record them. Data-entry burden is therefore higher, not lower.
- **Human scientific decisions are not reduced** by any workflow (source selection, target estimand, per-source estimand/provenance, Stage C judgement with 5 reasons, uncertainty, assessor, date, interpretation).
- W2 line count depends on the programmer (one validator, the same agent family as the implementer); another analyst could write shorter or longer code.
- Wall times compare machine time on one VM; R times include interpreter start-up and package loading; they say nothing about user time.

## Deviations
- *Failure recovery* (protocol 2.3) was not measured by the driver; behaviour on invalid input is recorded in the platform matrix and adversarial review (CLI exit 2 without traceback; Web lists validation errors and renders nothing).
- First driver run failed (`Page.wait_for_function` uses eval, blocked by the app CSP); replaced by polling with `page.evaluate`. No measurement from the failed run is used.
