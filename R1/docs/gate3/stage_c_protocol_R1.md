# Stage C targeted validation: prespecified protocol (Gate 3)

Committed before any Stage C simulation output was generated. Code: `code/sim_stagec_R1.py`. It reuses the data-generating model, constants and borrowing engine of the confirmatory simulation (`code/simulation_R1.py`, `code/kotha_borrow.py`) without modifying them. This is a secondary, targeted study added at Gate 3. It does not replace or reinterpret the confirmatory protocol (`docs/simulation_protocol_R1.md`).

## Aim
To test whether a reproducible Stage C credibility assessment that uses only information an analyst could observe in published aggregate reports reduces harmful borrowing without discarding beneficial borrowing, relative to robust MAP alone and to the KOTHA rule without Stage C.

## Observable design descriptors (no oracle)
Stage C may not use the latent bias $b$, the effect modifier $\Delta$ or validity labels. It uses two descriptors.
1. Negative-control outcome (NCO; Lipsitch, Tchetgen Tchetgen and Cohen 2010). Each observational study reports a log odds ratio for an outcome on which treatment has no effect. The reported value is $z_i \sim N(\rho b, s_i^2 + \tau_O^2)$, with $s_i$ equal to the standard error of that study's primary estimate, $\tau_O$ the confirmatory observational heterogeneity SD, and $\rho\in\{1, 0.5\}$ the fraction of primary-outcome bias that the NCO shares. $\rho=0.5$ represents an imperfect negative control, so that Stage C is not given exact knowledge of the bias.
2. Case-mix descriptor. Each source reports the proportion of patients from stratum $U$. Trials report the share they enrolled; observational studies report $\pi_O$.

## Stage C rule (fixed before the run)
External evidence is judged credible only if both conditions hold:
- (NCO equivalence) the 90% confidence interval of the inverse-variance pooled NCO log odds ratio lies within $\pm 0.10$, a two one-sided tests rule at the 5% level with margin 0.10;
- (case mix) the absolute difference between the observational and the target $U$ share is at most 0.15. The target share is $\pi_T = 0.25$ for the full-population estimand and 1 for the stratum-$U$ estimand.

A secondary variant uses only the NCO condition.

## Methods compared (same data, estimand and information set)
| Label | Rule |
|---|---|
| RCT-only | random-effects RCT-only, as in the confirmatory protocol |
| Fixed PP a=0.3 | fixed power prior, α = 0.3 |
| Robust MAP w=0.5 | robust MAP alone |
| KOTHA without Stage C | confirmatory KOTHA rule (information and relevance gate, predictive conflict test, robust MAP) |
| KOTHA with Stage C | KOTHA rule with Stage C added: borrow only if it allows borrowing and Stage C judges the evidence credible |
| KOTHA with Stage C (NCO only) | secondary: as above, without the case-mix condition |
| Robust MAP + Stage C | secondary: robust MAP whenever Stage C passes, with no information or conflict gate; isolates the Stage C effect |

## Scenarios
Full factorial, 72 scenarios × 1,000 replicates. Seeds are 20261122 + 1000 + scenario index.
- Observational bias $b \in \{0, -0.10, -0.25\}$.
- NCO bias transfer $\rho \in \{1, 0.5\}$.
- RCT size per arm $\in \{200, 2500\}$ (uninformative and informative trials).
- $\theta_0 \in \{\log 0.8, 0\}$.
- Population configuration:
  - (M) matched: $\Delta=-0.4$, $\pi_O=\pi_T=0.25$, target = full-population effect. Borrowing is valid if $b=0$.
  - (X) mismatched: $\Delta=-0.4$, $\pi_O=0.60$, target = full-population effect. Borrowing is never valid.
  - (U) underrepresented target: $\Delta=-0.4$, trials contain 10% stratum $U$, observational studies report stratum $U$ only, target = stratum-$U$ effect. Borrowing is valid if $b=0$.

## Prespecified operating characteristics and decision loss
All are reported for every scenario, with Monte Carlo standard errors.
- Bias, empirical SE, RMSE, coverage, mean interval width, rejection rate. The rejection rate is type I error when the target effect is 0 and power otherwise.
- Beneficial borrowing frequency: P(borrow | valid). Harmful borrowing frequency: P(borrow | invalid).
- Verdicts against RCT-only use the confirmatory rules:
  - helps: RMSE lower by more than 2 MCSE, with coverage ≥ 0.90 and type I error ≤ 0.05 + 2 MCSE;
  - harms: RMSE higher by more than 2 MCSE, inflated type I error, or coverage < 0.90.
- Primary contrast: KOTHA with Stage C versus robust MAP alone and versus KOTHA without Stage C, on harmful borrowing frequency in invalid scenarios and on RMSE in valid scenarios with uninformative trials, where refusing to borrow costs precision.
- Guard against a trivial always-reject rule: such a rule is identical to RCT-only. Stage C is credited only if it keeps a beneficial borrowing frequency of at least 0.5 in valid scenarios with $\rho=1$ and also lowers harmful borrowing frequency. The cost of precision is reported as the RMSE ratio to robust MAP in valid scenarios.
- No composite score. No scenario is excluded.

## Interpretation limits (fixed in advance)
The NCO model assumes that the NCO shares a known fraction of the bias. Real negative controls may share none of it. The results therefore show what an observable bias indicator could achieve under these assumptions; they do not show that Stage C works in practice. Case-mix mismatch with true effect modification cannot be detected from outcome data, only from reported case mix.
