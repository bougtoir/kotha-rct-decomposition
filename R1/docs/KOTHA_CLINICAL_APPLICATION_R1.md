# KOTHA R1 — Illustrative Prospective Trial-Design Calculation (Gate 2A)

**Label for the manuscript:** *illustrative prospective trial-design calculation*. This is **not** prospective validation of KOTHA. Code: `R1/code/design_illustration_R1.py`. Outputs: `results/design_illustration_R1.csv`, `results/design_subgroup_precision_R1.csv`, `tables/TableR1_4*.md`, Fig. 3A R1.

## Question
A future statin trial targeting HF patients under-represented in CORONA/GISSI-HF: how many events and patients would be needed, and how precise would existing-size or subgroup analyses be?

## Assumptions (all explicit)
- Outcome: all-cause death over a 3-year horizon. Exponential survival with constant hazard.
- Baseline risk scenarios use corrected inputs (approximate deaths per 100 person-years):
  - S1: pooled RCT populations, 8.8 → 3-year control risk 23%.
  - S2: community cohort (Go 2006), 13.9 → 34%.
  - S3: advanced HF (Mozaffarian 2004), 27.6 → 56%.
- These are descriptive rates from heterogeneous follow-up. They are not causal.
- Clinically relevant effect: HR 0.85 (sensitivity 0.90). Same as Stage B.
- **Constant HR across risk.** Higher baseline risk raises the absolute risk reduction and event yield, not the relative effect. A higher-risk population may equally have a *smaller* relative effect (competing non-cardiovascular deaths, frailty). This is a key uncertainty and is not assumed away.
- Two-sided 5% test, 80% power, 1:1, Schoenfeld approximation (events = 4(z₀.₉₇₅ + z₀.₈)² / (log HR)²). No dropout, no cross-over, no competing-risk adjustment. Real designs must inflate N.

## Results (from `TableR1_4_design_illustration.md`)
- Required events are identical across risk scenarios: 1,189 at HR 0.85; 2,828 at HR 0.90.
- Required N falls with baseline risk:
  - HR 0.85: 5,468 (S1), 3,707 (S2), 2,228 (S3);
  - HR 0.90: 12,702, 8,625, 5,203.
- Illustrative NNT at 3 years, if HR 0.85 holds: 32, 23, 17.
- Power of a trial of the existing RCT size (N = 9,585) at HR 0.90: 68% (S1), 84% (S2), 97% (S3). At HR 0.85 it is ≥ 96% in all scenarios.
- **Subgroup precision** (S3 risk, HR 0.85): a high-risk subgroup making up 10% or 25% of a 9,585-patient trial gives power 45% or 83%.

**Enrichment.** Enrolling higher-risk patients reduces N for a fixed HR. However, (i) it changes the estimand to the higher-risk population, and (ii) it gains nothing if the relative effect is attenuated in that population. A dedicated trial or stratified randomisation with a prespecified subgroup estimand is the direct way to answer the underserved-population question. Borrowing observational evidence is not.

## Manuscript use (Gate 2B)
This answers reviewer request R-PDF "example of future RCT design". It replaces the "Module K counterfactual power" narrative as the clinical application.
