# KOTHA Gate 3 — Mathematical and causal audit

## Estimand (MS 2.1, Stage A)
Population: target population T (mixture of trial-like stratum R and underrepresented stratum U, share π_T); contrast: assignment to treatment vs control (intention-to-treat); endpoint: all-cause mortality; follow-up: trial-specific (CORONA 32.8 months median, GISSI-HF 3.9 years median; magnesium short-term/30-day); scale: log HR (statins), log OR (magnesium) — not interchanged; intercurrent events: treatment policy for trials; observational sources estimate treatment received (different estimand, stated).

## Mechanisms separated (MS 2.1)
Precision loss / low event rate (precision only, not θ_R on relative scale) · underrepresentation (matters only with effect modification Δ) · nonadherence/switching (changes estimand) · confounding/selection (bias b) · nontransportability · nonidentifiability.

## Identification
- RCT-only identifies θ_R; θ_U only if trials enrol U (finite-sample imprecision otherwise).
- Aggregate observational data identify θ_O + b. Borrowing for θ_T additionally needs b ≈ 0 (conditional exchangeability, positivity, consistency) and θ_O = θ_T.
- **Two-world proof** (`R1/code/two_worlds_R1.py`): World A (Δ = 0, b = −0.25) and World B (Δ = −0.25, b = 0) with trials excluding U produce bit-identical datasets from the same seeds (assert passes); targets differ by 0.25; for any estimator, |bias_A| + |bias_B| ≥ 0.25 (observed: 0.250 for every borrowing method, 0.258 RCT-only). Fix applied: confirmatory generator computes observational SEs at the causal effect; the two-world example uses a common reduced form (max relative SE difference 2.9%, stated in MS 3.4).
- Prior-data compatibility (`compatibility`: z = (m_R − m_E)/√(V_R + V_E + T²_E), two-sided p) is a necessary, not sufficient, check; it never establishes exchangeability (MS 2.1, 2.2 C).

## Code semantics (`R1/code/kotha_borrow.py`)
| Component | Implementation | Audit |
|---|---|---|
| Likelihood | normal–normal RE on log effects; τ ~ HalfNormal(0.5) on grid with quadrature weights | correct; grid integrates over τ, log-weights normalised with logsumexp |
| RCT-only prior | μ ~ N(0, 10²) | vague, proper |
| External summary | MAP: RE synthesis of external estimates → m_E, V_E, predictive T²_E | correct |
| Fixed power prior | N(m_E, V_E/α) | for normal summary data this is the normalised power prior at fixed α |
| Normalised power prior | uniform discrete prior over α grid (0.01–1, 100 pts empirical; 0.05–1, 20 pts simulation), components N(m_E, V_E/α); posterior α weights via marginal likelihood | correct (normalising constant analytic for normal); grid differs between empirical and simulation — documented |
| Robust MAP | (1 − w) N(m_E, V_E + T²_E) + w N(m_E, 2²); posterior component weights updated by marginal likelihood | correct; vague component centred at m_E (standard RBesT-style choice) |
| Posterior | finite normal mixture; quantiles by bisection | intervals are Bayesian credible intervals; coverage evaluated only by simulation |
| KOTHA gate | borrow robust MAP iff information fraction < 1 or relevance inadequate, and conflict p ≥ 0.05 | selects between existing posteriors; no new estimator |
| Rejection | P(benefit) > 0.975 | one-sided decision rule; type I error = rejection under null |

## Posterior vs frequentist intervals
MS reports 95% CrI for syntheses and 95% CI for individual studies (Figure 3 axis title); frequentist coverage of CrIs is a simulation operating characteristic only.

## Information sufficiency → borrowing strength
Information fraction gates whether borrowing could matter; it does not set the weight. A single optimal α is not identified because b is not identified (two-world). Weight is set by the robust MAP mixture (prespecified w = 0.5) and reported; tipping point and α-grid are sensitivity analyses (MS 2.2 D–E).

## Verdict
No mathematical error found in the current implementation. Residual: grid resolution differences for NPP; HalfNormal(0.5) τ prior sensitivity not re-run in Gate 3 (Gate 2A sensitivity retained).
