# KOTHA R1 Simulation Protocol (ADEMP), prespecified

Status: **CONFIRMATORY PROTOCOL**. Committed to git before any confirmatory simulation output exists. Code: `R1/code/simulation_R1.py`. Engine: `R1/code/kotha_borrow.py`. Before this commit the only runs were a smoke test (≤5 replications, output discarded) to check that the code executes.

## A. Aims
1. Estimate the benefits and harms of borrowing observational evidence when RCTs exclude part of the target population. Methods compared: fixed-α, always-borrow, normalised power prior, robust MAP, and the KOTHA-guided workflow, against RCT-only.
2. Quantify the type I error inflation caused by borrowing biased or incompatible external evidence.
3. Assess whether the KOTHA gate (information sufficiency × population relevance × conflict) reduces harmful borrowing (decision performance).
4. In an underserved-population scenario set, separate (i) loss of precision, (ii) target-population mismatch and (iii) treatment-effect heterogeneity.

## D. Data-generating mechanisms

**Strata**
- Represented stratum R: control risk 0.10.
- Underserved high-risk stratum U: control risk 0.30.
- Target-population share of U: π_T = 0.25.

**Treatment effects** (conditional log-OR)
- θ_R = θ0 − π_T·Δ and θ_U = θ_R + Δ.
- Hence the target-population average E_T = (1−π_T)θ_R + π_T θ_U = θ0 exactly.

**RCTs**
- k_R = 4 trials, 1:1, n per arm ∈ {400 (low information), 2500 (high information)}.
- Trial-level heterogeneity: u_j ~ N(0, 0.05²) added to the stratum log-ORs.
- U share inside the RCTs: rct_U (0 in the main set).
- Events are binomial per arm and stratum. The trial log-OR and SE are computed from the pooled arm counts (0.5 continuity correction only when a cell is zero).

**Observational cohorts**
- k_O = 5, n = 5000 per group, U share π_O.
- True cohort effect: (1−π_O)θ_R + π_O θ_U + b (additive bias b) + v_k, with v_k ~ N(0, 0.05²).
- SE from expected cell counts × √1.5 (design effect for adjustment). The estimate is drawn with exactly this sampling SD, so the reported SE matches the noise actually generated. This fixes Gate 1 finding S-8.

**Main factorial: 48 scenarios, target E_T**

| Factor | Levels |
|---|---|
| θ0 | log 0.80 (non-null); 0 (null) |
| Δ (effect modification) | 0 (none); −0.4 (clinically meaningful; OR ratio 0.67) |
| b (observational bias) | 0; −0.10 (moderate); −0.25 (substantial) |
| π_O (source compatibility) | 0.25 (case mix = target, compatible); 0.60 (case mix ≠ target, incompatible when Δ ≠ 0) |
| RCT n per arm | 400; 2500 |

RCTs exclude U (rct_U = 0), so population relevance is inadequate by design.

**Underserved set: 18 scenarios, target E_U = θ_U**
- θ_R = θ0 and θ_U = θ0 + Δ; n per arm = 2500 (adequate overall information).
- The cohorts report U-specific estimates: n_U = 3000 per group, k_O = 5.

| Sub-scenario | rct_U | Δ | Interpretation |
|---|---|---|---|
| U-a precision | 0.10 | 0 | U represented but sparse; relevance adequate |
| U-b mismatch | 0 | 0 | U excluded, no heterogeneity |
| U-c mismatch + HTE | 0 | −0.4 | U excluded, effect differs |

Each sub-scenario is crossed with θ0 ∈ {log 0.80, 0} and b ∈ {0, −0.10, −0.25}.

**Replications and seeds**
- 1,000 replications per scenario.
- Seed = 20261122 + scenario index (numpy default_rng).
- MCSE for a coverage near 95% is ≈ 0.7 pp; for a rejection rate near 50% it is ≈ 1.6 pp.

## E. Estimands
- Primary (main set): E_T, the average conditional log-OR in the target population.
- Primary (underserved set): E_U.
- Secondary (reported for interpretation, not used for ranking): E_R = θ_R, which the RCT-only analysis targets in the main set.
- Every method is evaluated against the same primary estimand within a set.

## M. Methods (all from `kotha_borrow.py`; τ ~ HN(0.5), τ grid of 41 points on [0, 2])
1. RCT-only: Bayesian random effects, μ ~ N(0, 10²).
2. Fixed-α power prior, α = 0.3.
3. Always-borrow (α = 1).
4. Normalised power prior, α ~ U(0,1) on a 20-point grid in [0.05, 1].
5. Robust MAP, w_vague = 0.5. **Primary borrowing method.**
6. KOTHA-guided (primary workflow). Stage B info fraction, with MCID 0.85, from the DL SE of the RCTs. Relevance adequate iff rct_U > 0. Predictive conflict test at p < 0.05. Borrowing uses robust MAP.
7. KOTHA-guided, mean-based conflict test (secondary; see method-selection §4).
8. Observational-only (reference): Bayesian random effects on the cohorts.

Point estimate: posterior mean of μ. Interval: 95% equal-tailed credible interval. Benefit claim: P(μ < 0) > 0.975.

## P. Performance measures (each with MCSE; Morris et al. 2019)
- Bias, empirical SE, RMSE, coverage of the primary estimand, mean interval width.
- Rejection rate: type I error when the primary estimand = 0, power otherwise.
- Workflow 6/7 decision performance:
  - Borrowing is **valid** iff E[external] equals the primary estimand: main set b = 0 and (Δ = 0 or π_O = π_T); underserved set b = 0.
  - Report P(borrow | valid), P(no borrow | invalid) and the overall decision accuracy.
- For robust MAP: mean posterior weight on the informative component.
- No composite score.

## Interpretation rules (fixed in advance)
- "Borrowing helps": RMSE lower than RCT-only by more than 2 MCSE, with coverage ≥ 90% and type I error ≤ 5% + 2 MCSE in the matching null scenario.
- "Borrowing harms": RMSE higher than RCT-only by more than 2 MCSE, **or** type I error above 5% + 2 MCSE, **or** coverage below 90%.
- Report where RCT-only is preferable and where no method identifies E_U (U-c with b ≠ 0).

## Exploratory vs confirmatory
- Confirmatory: everything above.
- Post hoc sensitivity analyses, if any, are labelled as such in the results file.
