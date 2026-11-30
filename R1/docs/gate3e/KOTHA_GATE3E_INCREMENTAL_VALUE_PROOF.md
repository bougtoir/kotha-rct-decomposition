# KOTHA Gate 3E — Incremental value proof

Analytical freeze: no new simulation grid was run. All values are from the frozen Stage C outputs (`results/stagec_summary_R1.json`, `tables/TableG3_stagec_*.csv`; 72 scenarios × 1,000 replications, seeds `20261122 + 1000 + scenario`) and the confirmatory simulation (`results/simulation_performance_R1.csv`; 66 scenarios × 1,000, seeds `20261122 + scenario`). Three scenarios of each simulation were re-run from source in Gate 3E and matched the stored raw output to ≤4.4e-16.

## 1. Headline (stated prominently)

**No net benefit of the KOTHA workflow over robust MAP — with or without the same observable credibility screen — was demonstrated.** This is now stated in the Abstract, Section 3.5, Section 4.1, the response to AE-1, and the cover letter.

## 2. Definitions and denominators (audited)

| Quantity | Definition (code) | Denominator |
|---|---|---|
| Harmful borrowing frequency | mean of `borrowed` over replications in scenarios with `valid == False` (`stagec_summary_R1.py` l.42) | 56 invalid scenarios × 1,000 = 56,000 replications |
| Beneficial borrowing frequency | same, `valid == True` | 16 valid scenarios × 1,000 = 16,000 |
| Beneficial, ρ = 1 | valid scenarios with full NCO bias transfer | 8 × 1,000 = 8,000 |
| Type I error | `mean(p_benefit > 0.975)` in scenarios with target = 0 | per scenario, 1,000 |
| Verdict "harms" | RMSE − RMSE(RCT-only) > 2 MCSE, **or** type I error inflated, **or** coverage < 0.90 (absolute) | per scenario |
| Verdict "helps" | RMSE improvement > 2 MCSE and coverage ≥ 0.90 and no type I error inflation | per scenario |

"Valid" is a data-generating label used only for evaluation. Stage C (`sim_stagec_R1.py::stage_c`) uses only the simulated negative-control estimate `z` (generated from `rho*obs_bias` plus sampling noise — the decision rule sees the noisy aggregate, never `obs_bias`, `delta` or `valid`) and the reported case-mix shares `pi_O`, `pi_target`. No oracle information enters the decision. Thresholds (±0.10 NCO 90% CI, case-mix ≤ 0.15, guard ≥ 0.5) were committed in `stage_c_protocol_R1.md` at `5c82bac5e` before output (`46030737b`).

Caveat found in Gate 3E: "harmful borrowing" is a validity label, not an outcome. Robust MAP alone borrowed in every invalid replication yet was judged *helpful* in 44 and harmful in 8 of 56 invalid scenarios. All 16 "harms" verdicts of KOTHA with Stage C in invalid scenarios are coverage failures shared by RCT-only (stratum-U target with effect modification; RCT-only coverage 0.028–0.798), i.e. nonidentification, not borrowing. Both facts are now in Section 3.5.

## 3. Claim–evidence–comparator matrix

| Method | Harmful borrow | Beneficial borrow (ρ=1) | Max type I error | Min coverage | Valid small-trial mean RMSE | Invalid scen. harms/helps | Valid scen. harms/helps |
|---|---|---|---|---|---|---|---|
| RCT-only | 0 | 0 | 0.001 | 0.024 | 0.280 | reference | reference |
| Robust MAP (w = 0.5) | 1.000 | 1.000 (1.000) | 0.033 | 0.464 | **0.156** | 8 / 44 | 4 / 12 |
| Robust MAP + Stage C screen | 0.057 | 0.628 (0.631) | 0.001 | 0.028 | 0.211 | 16 / 4 | 4 / 12 |
| KOTHA without Stage C | 0.564 | 0.764 (0.764) | 0.033 | 0.032 | 0.177 | 20 / 26 | 7 / 9 |
| KOTHA with Stage C | **0.039** | 0.488 (0.490) | 0.001 | 0.028 | 0.221 | 16 / 4 | 8 / 8 |
| KOTHA with NCO-only screen | 0.154 | 0.488 | 0.010 | 0.028 | 0.221 | 16 / 12 | 8 / 8 |
| Fixed PP α = 0.3 | 1.000 | 1.000 | 0.918 | 0.081 | 0.072 | 36 / 20 | 4 / 12 |

Fixed PP α = 0.3 has the lowest valid-scenario RMSE (0.072) but type I error up to 0.918 when invalid; this is why RMSE in valid scenarios alone cannot rank methods.

MCSE: max rejection MCSE 0.016, max RMSE MCSE 0.007 (per scenario); pooled borrowing frequencies have MCSE ≤ 0.004 (binomial, n ≥ 8,000).

## 4. Attribution

| Category | Claim | Evidence | Attributable to |
|---|---|---|---|
| (1) Estimation benefit from established methods | Discounted borrowing lowers RMSE and keeps type I error ≤ 0.107 (confirmatory) / 0.033 (Stage C) when evidence is valid | Table 3, Table 4 | **Robust MAP** (Schmidli 2014), not KOTHA |
| (2) Incremental decision/reporting benefit of KOTHA | Reduction of borrowing from invalid sources 1.000 → 0.057 | Robust MAP + screen | **The observable screen**, usable with robust MAP alone |
| | Further reduction 0.057 → 0.039 | KOTHA with Stage C | KOTHA information/conflict conditions — at cost 0.628 → 0.488 beneficial borrowing and higher RMSE (0.211 → 0.221). Not a demonstrated net gain |
| | Structured reporting (estimand, information fraction, relevance, credibility, RCT-only beside borrowed result, tipping point, required trial) | Workflow Stages A–F, both examples | KOTHA as a reporting standard; not empirically validated |
| (3) Nonidentification and design insight | Aggregate data cannot identify excluded-stratum effect / optimal α | Two-world construction (Supp. S10); \(\alpha^*=V_E/(V_E+\beta^2)\) | Mathematics; not specific to KOTHA |
| | Discounted external evidence replaces ≤ 270 of 1,189 events (161 at b_max 0.10) | Section 3.6 (hypothetical) | Illustrative design formulas |
| (4) Unvalidated hypotheses | Stage C thresholds generalize; workflow improves regulatory communication | none | Future work |

## 5. Why the paper remains useful without superiority

- It corrects published-style errors and reports a negative comparative result with prespecified protocols, which is itself informative for the borrowing literature.
- It separates three claims that are routinely conflated: estimation gain (robust MAP), screening gain (observable credibility checks) and what aggregate data cannot identify.
- It supplies testable components (Stage C thresholds, reporting items, design formulas) with code.
- No composite utility score was constructed.

## 6. 0.107 vs 0.112

Re-run of confirmatory scenario 34 (θ0 = 0, b = −0.25, π_O = 0.60, n = 400) from source: robust MAP and predictive KOTHA `P(benefit) > 0.975` = **0.107** (protocol definition, one-sided, reported); KOTHA two-sided 95% CrI excluding 0 = 0.112 (not the protocol metric; arises from 5 replications with the interval entirely above 0). Manuscript and response report only 0.107 and state the definition.
