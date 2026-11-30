# KOTHA Gate 3 — Simulation and comparator audit

## Confirmatory simulation (protocol `R1/docs/simulation_protocol_R1.md`, committed before run)
66 scenarios (48 main + 18 underserved) × 1,000; seeds 20261122 + scenario; 8 prespecified methods; `METHODS` unchanged by later additions. Raw `results/simulation_raw_R1.csv.gz` checksum verified; `pytest` 6/6 pass.

## Reconciliation of headline numbers
| Number in MS | Definition (code) | Check |
|---|---|---|
| 0.107 (robust MAP and KOTHA max type I error, main) | rejection = mean(P(benefit) > 0.975), `simulation_R1.py` l.120; max over 24 null main scenarios; scenario 34 | Reproduced from raw: one-sided rule 0.107. Two-sided CrI exclusion would give 0.112 for KOTHA predictive in scenario 34 — not the protocol metric. MS now states the rule explicitly (2.5). |
| 0.851 / 1.000 / 0.427 | Fixed PP α = 0.3 / always-borrow / NPP max type I error, main | Matches `TableR1_3c_summary_by_method.csv` |
| 76% | KOTHA predictive borrowing frequency in invalid **main** scenarios (`k_main_kp_invalid_pborrow` = 0.760); mean-based 0.603; underserved 0.387 | MS 3.3 refers to main set — consistent |
| Tipping point 0.91 (statins), 0.77 (magnesium) | smallest fixed α giving P(benefit) > 0.975 under RE; 0.70 for > 0.95 | Matches `empirical_R1.py` outputs |
| RCT-only max type I error 0.004, min coverage 0.917 | main set | Matches |
| MCSE | max type I error MCSE 0.010; coverage 0.016 | Stated in Table 3 note |

## Post hoc common-effect comparator (`sim_posthoc_ce_R1.py`)
Same datasets regenerated (assert max diff of RE RCT-only < 1e-9 passes); borrowing methods not refitted; labelled post hoc everywhere. Main: CE max type I error 0.053, mean power 0.574 vs RE 0.225, min coverage 0.421. Underserved: CE coverage down to 0. Conclusion "much of the power gained by borrowing was achieved by CE RCT-only" supported; verdicts repeated vs CE in Supp. S9 (Table 3 caption corrected from S10 to S9 in Gate 3).

## Stage C simulation
See `KOTHA_GATE3_STAGE_C_VALIDATION.md`. Same generator, interface, verdict rules; added methods only; separate protocol.

## Fair comparison checks
Same estimand per scenario for all methods; same external summary input; same τ prior; same decision threshold; RCT-only reference identical across confirmatory, CE and Stage C summaries. No composite score used. Always-reject trivial success prevented by the beneficial-borrowing guard (Stage C).

## Residual risks
Data-generating model is normal on log-OR scale with fixed K_R = 4 trials, K_O = 5 observational studies; no nonadherence; robust-MAP w fixed at 0.5 (w grid only in empirical sensitivity).
