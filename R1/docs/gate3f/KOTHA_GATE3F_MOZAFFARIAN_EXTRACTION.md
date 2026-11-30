# Gate 3F — Mozaffarian et al. (2004) full-text extraction

Source: Mozaffarian D, Nye R, Levy WC. Statin therapy is associated with lower mortality among patients with severe heart failure. Am J Cardiol 2004;93:1124–1129. doi:10.1016/j.amjcard.2004.01.039. PMID 15110204.

File: author-supplied publisher PDF, stored at `R1/data/raw/fulltext_private/mozaffarian2004_amjcard_main.pdf` (159,122 bytes; SHA-256 `678fbb69b5e90e88c2141afe844d80fafd66003a0280c2013b7241217a630de9`). The directory is git-ignored: the copyrighted PDF is kept in persistent local storage and is not committed or redistributed. Journal pages 1124–1129 = PDF pages 1–6. Text checked with `pdftotext` (layout and flow modes); tables read from the layout output.

## 1. Design and exposure

| Item | Value in paper | Location | Status |
|---|---|---|---|
| Parent study | PRAISE, randomized amlodipine vs placebo; statin use **not randomized** | p.1125 Methods | FULL-TEXT VERIFIED |
| Population | NYHA IIIB/IV and LVEF <30% despite treatment | p.1124 abstract; p.1125 Methods | FULL-TEXT VERIFIED |
| N | 1,153 | p.1124 abstract; p.1125 | FULL-TEXT VERIFIED |
| Statin users | 134 = 93 at baseline + 41 starting during follow-up (mean initiation 78 days, range 0–736) | p.1125 Results | FULL-TEXT VERIFIED |
| Non-users | 1,019 (Table 1 column header) | p.1126 Table 1 | FULL-TEXT VERIFIED |
| Follow-up | 1.3-year mean | p.1124 abstract | FULL-TEXT VERIFIED |
| Deaths | 413 (29 deaths/100 person-years) | p.1124; p.1125 Results; Table 2 | FULL-TEXT VERIFIED |
| Primary outcome | total (all-cause) mortality | p.1125 Methods | FULL-TEXT VERIFIED |
| Exposure model | time-varying: non-users contribute person-time until death, study end or statin initiation; users until death, study end or cessation; person-time and deaths within 2 weeks of cessation counted in the statin group; sensitivity analysis counting patients as treated after cessation | p.1125 Methods | FULL-TEXT VERIFIED |
| Arm-specific deaths | not reported | — | NOT DERIVED (not inferred from 413) |

## 2. Competing hazard ratios for total mortality (all hazard ratios; none is an OR or RR)

| Analysis | HR (95% CI) | Adjustment | Location | Role in R1 |
|---|---|---|---|---|
| Unadjusted | 0.38 (0.23–0.64) | none | Table 2, p.1127 | not used |
| Model 1 | 0.38 (0.23–0.65) | age, gender, diabetes, smoking, HF etiology, NYHA class, LVEF | Table 2, p.1127; abstract | Gate 3F sensitivity |
| Model 2 | 0.44 (0.26–0.75) | model 1 + SBP, amlodipine assignment, allopurinol, cholesterol, triglycerides, sodium, BUN, creatinine, hematocrit, WBC, lymphocytes | Table 2, p.1127 | Gate 3F sensitivity |
| Cox adjusted for propensity score | 0.43 (0.25–0.72) | propensity score as covariate | p.1127 text | Gate 3F sensitivity |
| Propensity-stratified | 0.52 (0.30–0.89) | 6 matched propensity blocks (1 user and 5 non-users excluded), within-block PS adjustment, inverse-variance summed | p.1127 text; abstract | **primary (unchanged)** |

0.38 is the model 1 (and unadjusted) value, not the fully adjusted model 2 value. 0.43 (PS-adjusted Cox) and 0.52 (PS-stratified) are different analyses.

## 3. Audit of the value used

- Used since Gate 2A: HR 0.52 (0.30–0.89). **Value correct.**
- Label in `statins_verified_values_R1.csv` / `statins_obs_R1.csv` was "propensity-score adjusted". **Mislabel**: it is the propensity-*stratified* estimate. Corrected to "propensity-score stratified (6 matched blocks, within-block PS adjustment; inverse-variance summed)". Text-only change; no number changed.
- Extraction rule, written down in Gate 3F before the alternative estimates were analysed: use the estimate reported in the source abstract after the most extensive confounding control. For this paper it selects the propensity-stratified HR, i.e. it ratifies the existing value. This rule is stated as a Gate 3F rule, not as part of the original 2A protocol.
- Approximate person-time rate used in the design illustration: 413/(1,153 × 1.3) = 27.6/100 person-years, versus the reported 29/100 person-years. The approximation (N × reported follow-up) is applied identically to all sources and is labelled approximate; it is not changed. Using 29 would make the illustrative event rate in the underrepresented stratum slightly higher; the design example is illustrative only.

## 4. Sensitivity to the choice of estimate (`code/mozaffarian_sensitivity_R1.py` → `results/gate3f_mozaffarian_sensitivity_R1.csv`)

| Mozaffarian input | k | External HR | Compatibility p | Robust MAP HR (95% CrI) | P(HR<1) | Fixed-PP tipping weight (P>0.975) |
|---|---:|---:|---:|---|---:|---|
| Primary PS-stratified 0.52 | 5 | 0.712 | 0.347 | 0.945 (0.622–1.191) | 0.767 | 0.91 |
| Model 2 0.44 | 5 | 0.692 | 0.349 | 0.949 (0.612–1.212) | 0.748 | not reached |
| PS-adjusted Cox 0.43 | 5 | 0.689 | 0.350 | 0.949 (0.610–1.216) | 0.746 | not reached |
| Model 1 0.38 | 5 | 0.671 | 0.357 | 0.953 (0.603–1.237) | 0.730 | not reached |
| Omitted | 4 | 0.733 | 0.404 | 0.949 (0.636–1.197) | 0.752 | not reached |

The primary row reproduces the stored Gate 3E result exactly. More extreme Mozaffarian inputs increase between-study heterogeneity in the observational set, widen the MAP prior and lower the posterior probability of benefit; none changes the statin conclusion (no borrowing; RCT-only primary; robust MAP sensitivity).

## 5. Estimand compatibility

- RCTs (CORONA, GISSI-HF): intention-to-treat effect of *assigned* rosuvastatin in chronic HF (CORONA: ischaemic systolic HF, age ≥60, NYHA II–IV; GISSI-HF: NYHA II–IV, any LVEF).
- Mozaffarian: association of *time-varying statin use* (as-treated, 2-week post-cessation carry-over) with mortality, in a nonrandomized comparison inside a trial of amlodipine, in NYHA IIIB/IV, LVEF <30% patients treated in the 1990s.
- Differences to keep separate: (i) **baseline risk** — 29 deaths/100 person-years versus a pooled approximate RCT rate of 8.8/100 person-years (`approx_rate_RCT`, results/empirical_results_R1.json), which changes absolute but not necessarily relative effects; (ii) **effect modification** — severity, ischaemic aetiology (83% vs 61% among users vs non-users, Table 1) and era could change the relative effect; (iii) **confounding** — prescribing/healthy-user bias, higher cholesterol and triglycerides among users (Table 1), unmeasured socioeconomic status and behaviours, acknowledged by the authors (p.1127: "our findings do not prove causality").
- The compatibility test (p = 0.347) shows only that the RCT and external summaries are not in strong statistical conflict; it cannot show that the estimands coincide. This is now stated in Section 2.4 of the manuscript and in the response to Comment 1.

## 6. Other sources (not supplied)

No CORONA primary PDF or Anker publisher PDF was found in the session attachments, `~/Downloads` or the repository (`find -iname '*.pdf'`). Their statuses are therefore unchanged: CORONA abstract-verified, with arm sizes secondary-verified through Lorgelly et al. 2010; Anker (two cohorts) abstract-verified with deaths and follow-up unverified. Go, Foody and Horwich remain abstract-verified. See `KOTHA_GATE3F_PRIMARY_SOURCE_LEDGER.csv`.
