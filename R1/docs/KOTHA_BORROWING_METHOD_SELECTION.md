# KOTHA R1: Borrowing-Method Selection (Gate 2A, D4)

This choice was fixed **before** the confirmatory simulation (see git history: this file and `simulation_protocol_R1.md` are committed before any `results/simulation_*` file). It was **not** fixed before the empirical re-analyses. Those were run first with the engine to check the corrected data (disclosed in §5).

## 1. Candidates evaluated

| Criterion | Fixed-α power prior | Normalised power prior (α estimated) | Robust MAP mixture |
|---|---|---|---|
| Estimand compatibility | Assumes the external mean equals the RCT-population mean, discounted by a fixed α | Same exchangeability assumption; α is learnt from RCT–external agreement | Same assumption for the informative component; a vague component allows non-exchangeability |
| Statistical validity with aggregate data | Valid for fixed α (constant normaliser). Choosing α from the data is not | Valid, but α is weakly identified from one RCT summary: its posterior is driven by the prior on α (Neuenschwander et al. 2009) | Valid. Mixture weights update by marginal likelihood (Schmidli et al. 2014) |
| Interpretability | α = "fraction of an external study's information" | Posterior mean α | Prior weight on "external is relevant" and its posterior update |
| Feasibility (summary data) | Closed form | Closed form over an α grid | Closed form (2 components) |
| Computational stability | High | High | High |
| Prior–data conflict | None: borrows the same amount whatever the conflict | Adaptive, but with low power when RCT information is small | Adaptive. The posterior weight on the informative component falls under conflict |
| Regulatory / clinical familiarity | Common as sensitivity analysis | Less common | Widely used for borrowing external controls |

## 2. Selection

- **Primary borrowing method: robust MAP**, prior weight on the vague component w = 0.5. The vague component is N(m_E, 2²), about unit information for a log hazard/odds ratio.
  - w = 0.5 rather than the 0.1–0.2 often used for historical RCT controls, because here the external sources are **observational**. A priori, they are as likely to be non-exchangeable as exchangeable.
  - w ∈ {0.2, 0.8} is reported as sensitivity.
- **Comparators:** RCT-only; fixed-α power prior (α = 0.3 as a pre-declared moderate value, plus the α grid {0.1,…,1.0} as sensitivity, plus tipping-point α); always-borrow (α = 1); normalised power prior with α ~ U(0,1).
- **Not used operationally:** any α chosen because it minimised error in a simulation (oracle).

## 3. External-evidence summary

The external studies are summarised with a Bayesian random-effects model, μ_E ~ N(0, 10²), τ_E ~ HN(0.5).
- m_E is the posterior mean of μ_E and V_E its posterior variance. T2_E = E[τ_E²].
- The MAP prior for the RCT-population mean is N(m_E, V_E + T2_E), a normal approximation to the predictive distribution.
- The power priors use the **mean** likelihood, N(m_E, V_E/α). This summary-level formulation is used in both the case studies and the simulation.
- The legacy study-level shared-τ power prior is implemented only to validate the engine against the submitted Table 1. It reproduces those values within MCMC error (statins α = 0.3: HR 0.85 (0.56–1.27) vs submitted 0.85 (0.55–1.24)).

## 4. KOTHA-guided workflow (decision rule)

- **Stage B.** Two separate checks:
  - Information sufficiency: Fisher information of the RCT pooled log effect (DL SE) divided by the information needed to detect a prespecified clinically relevant ratio (0.85; sensitivity 0.90) with two-sided α = 0.05 and 80% power.
  - Population relevance: a design-based judgement of whether the target population is represented under the RCT eligibility criteria.
- **Stage C.** Prior–data conflict, z = (RCT-only posterior mean − m_E) / sqrt(RCT-only posterior variance + V_E + T2_E). Conflict if p < 0.05.
- **Rule.**
  - Adequate information **and** adequate relevance → RCT-only.
  - Otherwise, conflict → RCT-only, and the external evidence is flagged as incompatible.
  - Otherwise → robust MAP.
- **Secondary variant (disclosed post-hoc addition):** a mean-based conflict test that omits T2_E. It was added after the empirical re-analysis showed the predictive test has low power when the external studies are heterogeneous. It is reported as secondary only.

## 5. Disclosure

The empirical re-analyses of the corrected data (statins, magnesium) were run before this file was written. They showed two things:
- (a) The predictive conflict test did not flag the statin RCT–observational discrepancy: p = 0.35 with the RCT random-effects model, p = 0.23 with the common-effect model.
- (b) The mean-based test did flag it under the common-effect model (p = 0.014).

Neither result was used to choose the primary borrowing method. Robust MAP was the Gate 1 recommendation (KOTHA_GATE2_HANDOFF.txt, D4). Both conflict-test variants are reported.

## 6. Post-protocol addenda (after confirmatory simulation; not used to change any confirmatory analysis)
1. **Design-credibility stage (Stage C).** The confirmatory simulation shows that statistical conflict tests miss most invalid-borrowing situations (60–76% borrowing rate when invalid). Gate 2B should therefore state that borrowing additionally requires a design-based judgement that the external estimate targets the same estimand with acceptable risk of bias. This stage is not simulated, because bias is not observable in practice. It is applied to the case studies as a documented judgement (statins: not credible → RCT-only primary, pending author decision A-1).
2. **RCT-only comparator with few trials.** With k = 2 (statins, Mg large trials), the Bayesian RE RCT-only interval is very wide (statins 0.62–1.54) because τ is barely identified. Common-effect results are therefore reported alongside random-effects results in every table (they already are). The manuscript must not present the RE width as "information loss".
