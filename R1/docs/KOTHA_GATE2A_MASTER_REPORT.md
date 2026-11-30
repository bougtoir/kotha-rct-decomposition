# KOTHA Gate 2A — Master Report (Scientific Reconstruction)

**Decision: CONDITIONAL GO for Gate 2B.** The scientific reconstruction is complete and reproducible. Gate 2B (manuscript prose) should start only after the author decides A-1 to A-4 (§5). Gate 2B has not been started.

## 1. What changed scientifically

| Item | Submitted | R1 (verified) |
|---|---|---|
| Statin RCT deaths | 1,385 (treatment arm only) | 2,788 (CORONA 1,487; GISSI-HF 1,301) |
| Statin RCT–OBS event-rate ratio | 0.51 | Withdrawn. Exploratory person-time ratio ≈ 0.62, not causal |
| Statin information fraction (HR 0.85) | — | 2.35 (adequate). At HR 0.90: 0.99 |
| Statin observational inputs | Values not matching sources | Abstract-verified adjusted HRs. DL HR 0.75 (0.69–0.82), I² 71% |
| Mg evidence set | 12 trials, no MAGIC, 8 of 12 values differ from source | Li 2007, 22 trials incl. MAGIC. DL OR 0.66 (0.53–0.82), FE 0.99 (0.94–1.05). ISIS-4 + MAGIC OR 1.05 (0.99–1.11) |
| Discounting | Fixed α, α = 0.3 headline | Robust MAP (w = 0.5) primary. NPP, fixed-α grid, tipping-point α as comparators/sensitivity |
| Simulation | Variance-inflated DL, no type I error, bias cancellation | Prespecified ADEMP, 66 scenarios × 1,000 reps, 8 methods, MCSE, verdict rules fixed in advance |
| Framing | "Correct structural information loss" | Responsible borrowing for under-represented populations: information sufficiency ≠ relevance ≠ borrowing validity |

## 2. Empirical case-study conclusions (R1)
- **Magnesium.**
  - MAGIC directly randomised the high-risk population the submitted paper argued was missing, and found no effect: OR 1.0 (0.9–1.2).
  - KOTHA decision is B1 → RCT-only. Large-trial information is adequate (fraction 4.0).
  - Borrowing pre-1995 small trials would require α ≥ 0.77 to claim benefit.
- **Statins.**
  - RCT-only: HR 0.97 (CE 0.90–1.05; RE CrI 0.62–1.54).
  - Robust MAP: HR 1.01 (RE) / 0.97 (CE). Fixed α = 0.3: HR 0.92 (0.46–1.14).
  - A conclusion of benefit (P(HR < 1) ≥ 0.975) needs α ≥ 0.91.
  - The statistical gate reads B2 → borrow. The design-based Stage C judgement proposes RCT-only primary (A-1).
  - **Under every option the substantive conclusion is the same: no reliable mortality benefit is shown for the target HF population.**

## 3. Simulation conclusions
See `KOTHA_SIMULATION_RESULTS_R1.md`.
1. Borrowing helps only when the external source is unbiased for the target estimand.
2. Fixed/always-borrow inflate type I error up to 85–100% otherwise.
3. Robust MAP limits harm (max type I 10.7%, min coverage 89%) but does not remove it.
4. KOTHA ≈ robust MAP (no superiority).
5. With an excluded population **and** true effect modification, the target effect is not identifiable from aggregate RCT + observational data. Conflict-adaptive methods behave like RCT-only (bias +0.40).
6. Disclosure needed: the RE RCT-only comparator with k = 4 is conservative.

## 4. Critical self-review (reviewer's view; must be addressed in 2B)

Ranked by severity / impact of the fix / feasibility.

**Top priority (required before resubmission)**
- *Claims (5):* The contribution is now a workflow, not a method, and shows no superiority over robust MAP. Fix: reframe as a prespecified methods-comparison study with explicit failure modes and the U-c non-identifiability result; change the title (A-2). Feasible now.
- *Reproducibility (4):* The data corrections must be disclosed in the response letter and cover letter, not silently fixed: statin deaths, Mg set/MAGIC, observational values, withdrawn 0.51 ratio. Feasible now.

**High priority**
- *Manuscript (1)/AE4:* Both case studies end without borrowing. The benefit shown is avoided false positives (fixed α = 0.3 vs robust MAP; tipping α 0.77–0.91), and this should be presented as such. Feasible now.
- *Statistical design (2):* The RE RCT-only comparator with k = 4 is conservative (coverage 99–100%). Fix: add a labelled post hoc common-effect RCT-only sensitivity in the simulation. Requires an additional run (~10 min).
- *Reproducibility (4):* Source verification is at PubMed-abstract level (63-row ledger). Fix: full-text page/table verification (A-4). Requires full-text access.

**Medium priority**
- *Statistical design (2):* Statin estimates mix HR and OR scales (log-HR used as an approximation to log-OR). Fix: state the assumption, plus a sensitivity analysis restricted to HR-reporting studies (all statin inputs are HRs).
- *Statistical design (2):* Confounding, adherence and time-to-event are not simulated; bias is an additive log-OR shift. Fix: state as a limitation; link to PRR-1.

**Optional**
- *Figures (3):* Fig. 6/7 R1 show 48/18 rows and are dense. Fix: move the full grid to the supplement and keep a condensed main figure with n = 400 and π_O = 0.6.

## 5. Decisions required from the author before Gate 2B
- **A-1 Statin primary decision.**
  - (a) Design-based RCT-only primary, robust MAP sensitivity (recommended).
  - (b) Statistical gate result: robust MAP primary.
  - The conclusion is unchanged under either option.
- **A-2 Title/claims.** Remove "Correct Structural Information Loss". Proposed: *"When should observational evidence be borrowed for populations under-represented in randomised trials? A prespecified workflow and simulation comparison of power-prior and robust MAP borrowing."*
- **A-3 Positioning.** Accept that KOTHA is presented as a decision/reporting workflow on top of robust MAP, with no superiority claim.
- **A-4 Source verification.** Accept abstract-level verification with a stated limitation, or provide full-text access for page/table verification.

## 6. Deliverables (R1/docs)
1. This report.
2. `KOTHA_CORRECTED_DATA_AUDIT.md`.
3. `KOTHA_ESTIMAND_AND_POPULATION_RELEVANCE.md`.
4. `KOTHA_BORROWING_METHOD_SELECTION.md`.
5. `KOTHA_SIMULATION_PROTOCOL_R1.md`.
6. `KOTHA_SIMULATION_RESULTS_R1.md`.
7. `KOTHA_INCREMENTAL_VALUE_R1.md`.
8. `KOTHA_CLINICAL_APPLICATION_R1.md`.
9. `KOTHA_REVIEWER_RESPONSE_EVIDENCE_MAP.md`.
10. `KOTHA_GATE2B_HANDOFF.txt`.

Reproduce: `bash R1/run_all_R1.sh`. The original submission files are unchanged.
