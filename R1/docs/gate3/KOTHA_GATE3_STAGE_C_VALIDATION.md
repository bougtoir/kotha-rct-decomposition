# KOTHA Gate 3 — Stage C targeted validation

Protocol: `R1/docs/gate3/stage_c_protocol_R1.md`, committed in `5c82bac5e` **before** any Stage C output was generated. Results committed in `46030737b`. Code: `R1/code/sim_stagec_R1.py` (simulation), `R1/code/stagec_summary_R1.py` (summaries and prespecified verdicts). Raw: `R1/results/stagec_raw_R1.csv.gz`.

## Design
- Reuses the confirmatory generator `simulation_R1.gen` and the common interface `kotha_borrow.py` (same estimands, same information set for every method).
- Observable descriptors only: (i) negative-control outcome (NCO) estimate per observational study, \(z_i\sim N(\rho b, s_i^2+0.05^2)\), \(\rho\in\{1,0.5\}\); (ii) reported share of stratum U. Stage C never sees \(b\), \(\Delta\) or the validity label.
- Rule: pooled NCO 90% CI within ±0.10 **and** |case-mix difference| ≤ 0.15. Secondary: NCO-only; robust MAP gated by Stage C alone.
- Factorial: \(b\in\{0,-0.10,-0.25\}\) × \(\rho\) × n/arm {200, 2500} × \(\theta_0\in\{\log 0.8, 0\}\) × configuration {M matched (π_O = π_T = 0.25), X mismatched (π_O = 0.60), U target stratum, trials 10% U, observational studies U only}; Δ = −0.4. 72 scenarios × 1,000 replicates; seeds `20261122 + 1000 + scenario`.
- Covers: compatible low-bias sources (b = 0, M/U), incompatible/biased sources (b < 0, X), informative (2,500/arm) and uninformative (200/arm) RCTs, underrepresented target (U).
- Prespecified outcomes: bias, empSE, RMSE, coverage, width, rejection (P(benefit) > 0.975), each with MCSE; beneficial/harmful borrowing frequency; verdicts helps/harms/no clear difference vs random-effects RCT-only (same rules as the confirmatory protocol); anti-trivial guard: Stage C credited only if harmful borrowing falls **and** beneficial borrowing ≥ 0.5 when ρ = 1.

## Results (Table 4, Figure 6, Supp. Table S12; full per-scenario metrics with MCSE in `R1/tables/TableG3_stagec_operating_characteristics.csv`)

| Method | Beneficial borrowing | Harmful borrowing | Max type I error | Min coverage | Mean RMSE, valid, 200/arm | Verdicts valid (helps/harms) | Verdicts invalid (helps/harms) |
|---|---:|---:|---:|---:|---:|---|---|
| Fixed PP α = 0.3 | 1.000 | 1.000 | 0.918 | 0.081 | 0.072 | 12/4 | 20/36 |
| Robust MAP w = 0.5 | 1.000 | 1.000 | 0.033 | 0.464 | 0.156 | 12/4 | 44/8 |
| KOTHA without Stage C | 0.764 | 0.564 | 0.033 | 0.032 | 0.177 | 9/7 | 26/20 |
| KOTHA with Stage C | 0.488 (ρ=1: 0.488) | 0.039 | 0.001 | 0.028 | 0.221 | 8/8 | 4/16 |
| KOTHA, NCO only | 0.488 | 0.154 | 0.010 | 0.028 | — | 8/8 | 12/16 |
| Robust MAP + Stage C | 0.628 | 0.057 | 0.001 | 0.028 | — | 12/4 | 4/16 |

RCT-only mean RMSE in valid 200/arm scenarios: 0.280. Maximum MCSE: bias 0.008, RMSE 0.007, coverage 0.016, rejection 0.016.

## Interpretation (prespecified criterion)
- Stage C reduced harmful borrowing by an order of magnitude and removed type I error inflation.
- **Guard not met**: beneficial borrowing 0.488 < 0.5 (ρ = 1). The NCO equivalence test has limited power with small observational studies.
- Robust MAP alone had lower RMSE in valid scenarios and fewer harms in invalid ones (8 vs 16; KOTHA-with-C harms all in configuration U, where RCT-only coverage of the stratum effect is also poor).
- Several "helps" verdicts for robust MAP in invalid scenarios arise because external bias offsets trial bias for the target — not a reliable basis for borrowing.
- Conclusion: **Stage C is not validated as superior**; it is reported as a transparent, observable-information credibility check that trades beneficial for harmful borrowing. This is stated in the Abstract, 3.5 and 4.3.

## Limits of the Stage C model
- NCO shares a known fraction ρ of the bias; real negative controls may share none or have their own bias.
- Case-mix descriptor assumes the U share is reported; design documentation, adjustment quality and ROBINS-I domains cannot be simulated without assuming the answer and were not.
- Configuration U has a single Δ; results do not cover heterogeneous modification.
