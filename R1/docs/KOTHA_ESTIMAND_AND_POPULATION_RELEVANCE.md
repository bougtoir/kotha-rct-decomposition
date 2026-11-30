# KOTHA R1 — Target Estimand and Population Relevance (Gate 2A, D3)

## 1. Reframing

**Withdrawn submitted premise.** "RCT meta-analyses suffer structural information loss because of selective enrolment and low event rates, which observational evidence can correct."

**R1 premise.** For a population that RCTs under-represent, the clinical question is whether the randomised evidence is *sufficient* and *relevant* for that population's target effect. Borrowing from external evidence is justified only when the external evidence estimates the same quantity. KOTHA is a prespecified decision workflow that keeps these questions separate and reports the consequences of each borrowing choice. It is not a correction for information loss.

Four distinctions, each enforced in the workflow (Fig. 1 R1):
- Low event rate ≠ insufficient information. Information is judged against a prespecified clinically relevant effect (OIS/Fisher information), not against event rates. Both case studies have adequate overall information (statins 2.35, magnesium large trials 4.0, at HR/OR 0.85).
- Adequate overall sample size ≠ adequate representation of a subgroup. This is judged by eligibility criteria and the number of subgroup events (`results/design_subgroup_precision_R1.csv`).
- Failure to reject a conflict test ≠ exchangeability. Statins: predictive conflict test p = 0.35, but mean-based common-effect test p = 0.014. Design-based credibility is judged separately (Stage C).
- Treatment-effect heterogeneity ≠ population mismatch. A population can be absent from RCTs while having the same effect. The simulation separates these (underserved set U-a/U-b/U-c).

## 2. Estimand template (Stage A) and the two case studies

| Attribute | Statins in HF | IV magnesium in AMI |
|---|---|---|
| Target population | adults with chronic HF typical of practice, including older patients with higher baseline mortality (community and Medicare cohorts) | patients with AMI, including older / reperfusion-ineligible patients |
| Treatment contrast | initiation of statin vs no statin | IV magnesium vs placebo/no magnesium at presentation |
| Outcome | all-cause mortality | short-term (≤30-day / in-hospital) all-cause mortality |
| Follow-up | trial follow-up (median 2.7–3.9 y); cohorts 1.3–3 y | ≤ 30 days |
| Summary measure | hazard ratio (conditional, as reported) | odds ratio |
| Intercurrent events | treatment discontinuation and cross-over: treatment-policy strategy (ITT) in RCTs; cohorts estimate an "initiator/user" contrast under no unmeasured confounding | treatment-policy |
| RCT relevance (B-rel) | partially inadequate. CORONA: ischaemic systolic HF, age ≥ 60. GISSI-HF: broad NYHA II–IV. Neither excludes elderly or high-risk patients, but both enrol trial-eligible patients with lower mortality (8.8 vs 14.3 per 100 person-years) | **adequate**. MAGIC randomised the high-risk elderly / reperfusion-ineligible stratum directly |
| Information (B-info) | adequate (2.35 at HR 0.85; 0.99 at HR 0.90) | adequate for the large trials (Fisher 4.0 at OR 0.85) |
| External evidence (C) | 5 adjusted cohort estimates. Exposure = statin use (prevalent / incident users), which differs from the randomised contrast. Risk of residual confounding (healthy-adherer effect) is high by design | 20 small RCTs. Same design, but earlier era (pre-thrombolytic standard of care), small-study effects |

## 3. Consequences for the case-study conclusions

**Magnesium.**
- B1: adequate information and adequate relevance. MAGIC directly studies the under-represented stratum. → RCT-only.
- The small-trial evidence conflicts with the large trials (mean-based test p = 0.012 with RE, p < 0.001 with CE). Even the predictive test is borderline (p = 0.11).
- Borrowing would import a small-study effect. Interpretation: "no evidence of benefit, including in the high-risk population; small-trial benefit not reproduced".

**Statins.**
- B2: adequate information, inadequate relevance for the community/high-risk population.
- The statistical gate alone would allow robust-MAP borrowing (predictive p = 0.35).
- Stage C design-credibility assessment: the cohort contrast (statin use) is not the RCT contrast (initiation under randomisation), and confounding risk is high. → **Proposed R1 primary decision: RCT-only, with borrowing analyses reported as sensitivity** (robust MAP HR 0.94, 0.62–1.19, RE; tipping α = 0.91 for P(benefit) ≥ 0.975).
- Interpretation: "RCT evidence does not show a mortality benefit. Observational associations may reflect confounding. Whether higher-risk community patients differ requires a targeted trial (Clinical Application R1)."
- This is a **judgement that the author must confirm** (Gate 2A decision point A-1).

## 4. Module H (revised role)

Module H is no longer a GRADE replacement or a re-rating device. It reports four auxiliary items alongside GRADE:
1. information fraction vs the clinically relevant effect;
2. population relevance (eligibility, baseline-risk distribution, subgroup events);
3. source compatibility (design-based + statistical, both shown);
4. how far conclusions change under borrowing (tipping-point α, robust-MAP weight).

GRADE certainty itself is rated by the standard GRADE domains (indirectness ↔ population relevance; imprecision ↔ information fraction). Module H does not upgrade certainty because observational evidence agrees.
