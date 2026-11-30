# Supplementary Material

When Should Observational Evidence Be Borrowed for Populations Underrepresented in Randomized Trials? A Decision Framework and Simulation Study

## S1. Corrections relative to the original submission

Three errors in the original submission changed its conclusions. First, the statin trial event count used deaths in the rosuvastatin arms only; the corrected count uses both arms (2,788 deaths), and the event-rate ratio of 0.51 reported in the original abstract is withdrawn. Second, the magnesium evidence set omitted MAGIC, which randomized 6,213 high-risk patients; the revised analysis uses the 22-trial set of Li et al. (2007). Third, the original simulation integrated observational evidence by inflating variances in a DerSimonian–Laird synthesis rather than by the power prior it described; all analyses now use a single implementation of each borrowing method, and the simulation was respecified and committed before it was run. In addition, most observational estimates in the original statin dataset did not match their sources and were re-extracted from the PubMed abstracts.

## S2. Source verification

Every input value was checked against the PubMed abstract of its source or, for magnesium, against the published dataset (metadat 1.6-0). Full texts were sought on 2026-11-22 through PubMed Central, Europe PMC and the publishers; no open-access copy was found for most articles, and publisher pages refused automated access. The full text of the Mozaffarian report, obtained by the author, was checked page by page: N, statin users (93 at baseline and 41 starting during follow-up), deaths, follow-up and exposure definition on pp. 1124–1125, and the competing hazard ratios in Table 2 and on p. 1127. The primary extraction is the propensity-stratified hazard ratio (0.52); the alternatives are model 1 (0.38), model 2 (0.44) and Cox adjustment for the propensity score (0.43). With each alternative the robust MAP hazard ratio was 0.95, 0.95 and 0.95, and 0.95 with the study omitted (primary 0.94). Arm-specific death counts are not reported and were not derived from the total. Values that do not appear in an abstract are labelled provisional (Table S1). The full text of the primary CORONA report, also obtained by the author, confirms 5,011 randomized patients (2,514 rosuvastatin, 2,497 placebo; p. 2253 and Table 1), 728 and 759 deaths from any cause (a secondary outcome; hazard ratio 0.95, 95% CI 0.86–1.05; Table 2), the median follow-up and analysis of all patients who received study drug with an unadjusted Cox model (p. 2253). The arm sizes also agree with a later report by the CORONA investigators (Lorgelly et al., 2010, Results and Table 1). The ledger records the identifier, outcome, numerator, denominator, follow-up, summary measure and verification status of each value.

## S3. Scale of the statin analyses

Both statin trials and all observational studies report hazard ratios, so the borrowing analysis is on a single log hazard ratio scale. To check that the RCT-only conclusion did not depend on this scale, I repeated it with crude risk ratios and odds ratios from arm-level deaths (Table S4); the conclusion was unchanged. Hazard ratios and odds ratios are not interchangeable, and observational adjusted hazard ratios cannot be converted to odds ratios without individual data, so these alternative scales were not used for borrowing. The magnesium example uses odds ratios throughout.

## S4. Post hoc common-effect comparator

The confirmatory protocol specified a random-effects RCT-only comparator. With four trials per replicate this comparator can be conservative, so that borrowing methods could appear beneficial partly because the reference analysis was wide. After the confirmatory results were available I therefore added a common-effect RCT-only analysis ($\tau=0$). It was fitted to the identical simulated datasets, regenerated from the stored seeds; the regenerated random-effects estimates matched the stored ones to within $10^{-9}$. No confirmatory method, estimand or interpretation rule was changed. Results are given in Tables S8 and S9 and are labelled post hoc wherever they appear.

## S5. Reproducibility

All results can be regenerated with the script run_all_R1.sh in the code repository. Seeds are 20261122 plus the scenario index. The numerical ledger (results/numerical_ledger_R1.json) contains every number used in the manuscript, and the manuscript, tables and this supplement are generated from it. Raw source files are checksummed (data/raw/SHA256SUMS and data/raw/SHA256SUMS_GATE2B), and the frozen analysis state is recorded in results/FREEZE_GATE2B_SHA256SUMS.

## Supplementary figures

![](FigureS1.png){width=6.3in}

Figure S1. Borrowing sensitivity and tipping points: posterior probability of benefit as a function of the fixed power-prior weight, under random-effects and common-effect RCT models, with robust MAP results for three prior weights under the random-effects RCT model. Horizontal lines mark probabilities of 0.95 and 0.975. (A) Statins. (B) Magnesium, with the 20 smaller trials as external evidence.



![](FigureS2.png){width=6.3in}

Figure S2. (A) Statins: crude proportion of patients who died during follow-up and approximate deaths per 100 person-years in the two trials and two observational cohorts (exploratory; populations, definitions and follow-up differ). (B) Magnesium: control-group mortality by trial and dataset year; MAGIC is labelled 2000 in the dataset and was published in 2002.

![](FigureS3.png){width=6.3in}

Figure S3. Main simulation factorial, every scenario: bias, root mean squared error, coverage and rejection rate for each confirmatory method.

![](FigureS4.png){width=6.3in}

Figure S4. Underrepresented-stratum scenarios, every scenario: bias, root mean squared error, coverage and rejection rate for each confirmatory method.

## Supplementary tables

Table S1. Source-verification ledger. Status records whether each value was verified against a PubMed abstract, a published secondary dataset, or remains provisional; the Mozaffarian and CORONA reports were also checked against author-supplied full texts; full texts could not be accessed for the other listed primary articles (no open-access copy; publisher access refused on 2026-11-22).

| study | role | case | pmid | doi | outcome | numerator_deaths | denominator | followup | measure | source_location | status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CORONA 2007 | RCT | statins | 17984166.0 | 10.1056/NEJMoa0706201 | all-cause death | 1487 | 5011 (2514/2497) | median 32.8 months | HR 0.95 (0.86-1.05), 95.0% CI; randomised ITT | PubMed abstract (data/raw/pubmed/pmid_17984166.txt) | FULL-TEXT VERIFIED against author-supplied NEJM PDF (N Engl J Med 2007;357:2248-61; sha256 08a86961...; not redistributed): 5011 randomized, 2514 rosuvastatin / 2497 placebo (p.2253; Table 1); death from any cause (secondary outcome) 728 vs 759, HR 0.95 (0.86-1.05), P=0.31 (p.2248; Table 2 p.2254; p.2256); median follow-up 32.8 months (p.2253); modified ITT (all patients who received study drug), unadjusted Cox (p.2253); one placebo death excluded from the analysis (Table 2 footnote); arm sizes 2514 rosuvastatin / 2497 placebo VERIFIED against Lorgelly et al. 2010 (CORONA investigators), Eur J Heart Fail 12:66-74, doi 10.1093/eurjhf/hfp172, Results para. 1 and Table 1 (data/raw/europepmc/PMC2796144_fullTextXML.xml); consistent with the primary report |
| GISSI-HF 2008 | RCT | statins | 18757089.0 | 10.1016/S0140-6736(08)61240-4 | all-cause death | 1301 | 4574 (2285/2289) | median 3.9 years | HR 1.0 (0.898-1.122), 95.5% CI; randomised ITT adjusted | PubMed abstract (data/raw/pubmed/pmid_18757089.txt) | VERIFIED against PubMed abstract; full text not accessed (no OA copy; publisher HTTP 403, 2026-11-22) |
| Mozaffarian 2004 | OBS | statins | 15110204.0 | 10.1016/j.amjcard.2004.01.039 | all-cause death | 413 | 1153 (134/1019) | mean 1.3 years | HR 0.52 (0.3-0.89), 95.0% CI; propensity-score stratified (6 matched blocks, within-block PS adjustment; inverse-variance summed) | PubMed abstract (data/raw/pubmed/pmid_15110204.txt) | FULL-TEXT VERIFIED against author-supplied publisher PDF (Am J Cardiol 2004;93:1124-1129; sha256 678fbb69...; not redistributed): N 1,153, 134 statin users (93 baseline + 41 initiated), 413 deaths, 1.3-year mean follow-up (p.1124-1125); time-varying as-treated exposure (p.1125); HR 0.52 (0.30-0.89) is the propensity-stratified estimate (p.1127); competing estimands model 1 0.38, model 2 0.44 (Table 2, p.1127), PS-adjusted Cox 0.43 (p.1127) used in Gate 3F sensitivity only |
| Go 2006 | OBS | statins | 17077375.0 | 10.1001/jama.296.17.2105 | all-cause death | 8235 | 24598 (12648/11950) | median 2.4 years | HR 0.76 (0.72-0.8), 95.0% CI; propensity and multivariable adjusted | PubMed abstract (data/raw/pubmed/pmid_17077375.txt) | VERIFIED against PubMed abstract; full text not accessed (no OA copy; publisher HTTP 403, 2026-11-22) |
| Foody 2006 | OBS | statins | 16490817.0 | 10.1161/CIRCULATIONAHA.105.591446 | all-cause death (3-year) |  | 54960 | 3 years | HR 0.82 (0.79-0.85), 95.0% CI; multivariable Cox adjusted | PubMed abstract (data/raw/pubmed/pmid_16490817.txt) | VERIFIED against PubMed abstract; full text not accessed (no OA copy; publisher HTTP 403, 2026-11-22); PROVISIONAL: deaths not in abstract |
| Anker 2006 (ELITE 2) | OBS | statins | 16846656.0 | 10.1016/j.ijcard.2006.03.057 | all-cause death |  | 3132 (397/2735) | not stated in abstract | HR 0.66 (0.47-0.93), 95.0% CI; multivariable adjusted | PubMed abstract (data/raw/pubmed/pmid_16846656.txt) | VERIFIED against PubMed abstract; full text not accessed (no OA copy; publisher HTTP 403, 2026-11-22); PROVISIONAL: deaths not in abstract, follow-up not in abstract |
| Anker 2006 (5 centres) | OBS | statins | 16846656.0 | 10.1016/j.ijcard.2006.03.057 | all-cause death |  | 2068 (705/1363) | not stated in abstract | HR 0.58 (0.44-0.77), 95.0% CI; multivariable adjusted | PubMed abstract (data/raw/pubmed/pmid_16846656.txt) | VERIFIED against PubMed abstract; full text not accessed (no OA copy; publisher HTTP 403, 2026-11-22); PROVISIONAL: deaths not in abstract, follow-up not in abstract |
| Horwich 2004 | OBS | statins | 14975476.0 | 10.1016/j.jacc.2003.07.049 | death or urgent transplantation |  | 551 | 1-year survival reported | HR 0.41 (0.18-0.94), 95.0% CI; multivariable adjusted | PubMed abstract (data/raw/pubmed/pmid_14975476.txt) | VERIFIED against PubMed abstract; full text not accessed (no OA copy; publisher HTTP 403, 2026-11-22); PROVISIONAL: deaths not in abstract; SENSITIVITY ONLY (composite outcome (urgent transplantation) differs from all-cause death) |
| Morton 1984 | RCT | magnesium |  |  | all-cause mortality (Li 2007 definition) | 1/2 | 40/36 | as extracted by Li 2007 | arm-level counts -> log OR | Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran) | SECONDARY SOURCE: Cochrane extraction (Li 2007) not re-checked against primary report; PROVISIONAL at primary-report level |
| Rasmussen 1986 | RCT | magnesium |  |  | all-cause mortality (Li 2007 definition) | 4/14 | 56/74 | as extracted by Li 2007 | arm-level counts -> log OR | Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran) | SECONDARY SOURCE: Cochrane extraction (Li 2007) not re-checked against primary report; PROVISIONAL at primary-report level |
| Smith 1986 | RCT | magnesium |  |  | all-cause mortality (Li 2007 definition) | 2/7 | 92/93 | as extracted by Li 2007 | arm-level counts -> log OR | Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran) | SECONDARY SOURCE: Cochrane extraction (Li 2007) not re-checked against primary report; PROVISIONAL at primary-report level |
| Abraham 1987 | RCT | magnesium |  |  | all-cause mortality (Li 2007 definition) | 1/1 | 48/46 | as extracted by Li 2007 | arm-level counts -> log OR | Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran) | SECONDARY SOURCE: Cochrane extraction (Li 2007) not re-checked against primary report; PROVISIONAL at primary-report level |
| Ceremuzynski 1989 | RCT | magnesium |  |  | all-cause mortality (Li 2007 definition) | 1/3 | 25/23 | as extracted by Li 2007 | arm-level counts -> log OR | Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran) | SECONDARY SOURCE: Cochrane extraction (Li 2007) not re-checked against primary report; PROVISIONAL at primary-report level |
| Shechter 1990 | RCT | magnesium |  |  | all-cause mortality (Li 2007 definition) | 1/9 | 50/53 | as extracted by Li 2007 | arm-level counts -> log OR | Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran) | SECONDARY SOURCE: Cochrane extraction (Li 2007) not re-checked against primary report; PROVISIONAL at primary-report level |
| Singh 1990 | RCT | magnesium |  |  | all-cause mortality (Li 2007 definition) | 6/11 | 81/81 | as extracted by Li 2007 | arm-level counts -> log OR | Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran) | SECONDARY SOURCE: Cochrane extraction (Li 2007) not re-checked against primary report; PROVISIONAL at primary-report level |
| Feldstedt 1991 | RCT | magnesium |  |  | all-cause mortality (Li 2007 definition) | 10/8 | 150/148 | as extracted by Li 2007 | arm-level counts -> log OR | Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran) | SECONDARY SOURCE: Cochrane extraction (Li 2007) not re-checked against primary report; PROVISIONAL at primary-report level |
| Shechter 1991 | RCT | magnesium |  |  | all-cause mortality (Li 2007 definition) | 2/4 | 21/25 | as extracted by Li 2007 | arm-level counts -> log OR | Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran) | SECONDARY SOURCE: Cochrane extraction (Li 2007) not re-checked against primary report; PROVISIONAL at primary-report level |
| Woods 1992 | RCT | magnesium |  |  | all-cause mortality (Li 2007 definition) | 90/118 | 1150/1150 | as extracted by Li 2007 | arm-level counts -> log OR | Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran) | SECONDARY SOURCE: Cochrane extraction (Li 2007) not re-checked against primary report; PROVISIONAL at primary-report level |
| Wu 1992 | RCT | magnesium |  |  | all-cause mortality (Li 2007 definition) | 5/12 | 125/102 | as extracted by Li 2007 | arm-level counts -> log OR | Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran) | SECONDARY SOURCE: Cochrane extraction (Li 2007) not re-checked against primary report; PROVISIONAL at primary-report level |
| Thogersen 1995 | RCT | magnesium |  |  | all-cause mortality (Li 2007 definition) | 4/8 | 130/122 | as extracted by Li 2007 | arm-level counts -> log OR | Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran) | SECONDARY SOURCE: Cochrane extraction (Li 2007) not re-checked against primary report; PROVISIONAL at primary-report level |
| Shechter 1995 | RCT | magnesium |  |  | all-cause mortality (Li 2007 definition) | 4/17 | 96/98 | as extracted by Li 2007 | arm-level counts -> log OR | Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran) | SECONDARY SOURCE: Cochrane extraction (Li 2007) not re-checked against primary report; PROVISIONAL at primary-report level |
| ISIS-4 1995 | RCT | magnesium |  |  | all-cause mortality (Li 2007 definition) | 2216/2103 | 29011/29039 | as extracted by Li 2007 | arm-level counts -> log OR | Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran) | SECONDARY SOURCE: Cochrane extraction (Li 2007) not re-checked against primary report; PROVISIONAL at primary-report level |
| Bhargava 1995 | RCT | magnesium |  |  | all-cause mortality (Li 2007 definition) | 3/3 | 40/38 | as extracted by Li 2007 | arm-level counts -> log OR | Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran) | SECONDARY SOURCE: Cochrane extraction (Li 2007) not re-checked against primary report; PROVISIONAL at primary-report level |
| Urek 1996 | RCT | magnesium |  |  | all-cause mortality (Li 2007 definition) | 1/0 | 31/30 | as extracted by Li 2007 | arm-level counts -> log OR | Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran) | SECONDARY SOURCE: Cochrane extraction (Li 2007) not re-checked against primary report; PROVISIONAL at primary-report level |
| Raghu 1999 | RCT | magnesium |  |  | all-cause mortality (Li 2007 definition) | 6/18 | 169/181 | as extracted by Li 2007 | arm-level counts -> log OR | Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran) | SECONDARY SOURCE: Cochrane extraction (Li 2007) not re-checked against primary report; PROVISIONAL at primary-report level |
| MAGIC 2002 (Lancet; labelled "MAGIC 2000" in Li 2007 dataset) | RCT | magnesium | 12401244.0 | 10.1016/S0140-6736(02)11278-5 | all-cause mortality (Li 2007 definition); 30-day | 475/472 | 3113/3100 | 30 days | arm-level counts -> log OR | Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran); PubMed abstract pmid_12401244.txt | VERIFIED: counts match PubMed abstract and Li 2007 dataset; eligibility: included by Li 2007 (Cochrane inclusion criteria); full text not accessed (no OA copy; publisher HTTP 403, 2026-11-22) |
| Gyamlani 2000 | RCT | magnesium |  |  | all-cause mortality (Li 2007 definition) | 2/10 | 50/50 | as extracted by Li 2007 | arm-level counts -> log OR | Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran) | SECONDARY SOURCE: Cochrane extraction (Li 2007) not re-checked against primary report; PROVISIONAL at primary-report level |
| Santoro 2000 | RCT | magnesium |  |  | all-cause mortality (Li 2007 definition) | 0/1 | 75/75 | as extracted by Li 2007 | arm-level counts -> log OR | Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran) | SECONDARY SOURCE: Cochrane extraction (Li 2007) not re-checked against primary report; PROVISIONAL at primary-report level |
| Zhu 2002 | RCT | magnesium |  |  | all-cause mortality (Li 2007 definition) | 101/134 | 1691/1488 | as extracted by Li 2007 | arm-level counts -> log OR | Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran) | SECONDARY SOURCE: Cochrane extraction (Li 2007) not re-checked against primary report; PROVISIONAL at primary-report level |
| Nakashima 2004 | RCT | magnesium |  |  | all-cause mortality (Li 2007 definition) | 1/3 | 89/91 | as extracted by Li 2007 | arm-level counts -> log OR | Li 2007 Cochrane CD002755 via metadat::dat.li2007 v1.6-0 (data/raw/cran) | SECONDARY SOURCE: Cochrane extraction (Li 2007) not re-checked against primary report; PROVISIONAL at primary-report level |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Table S2. Magnesium: meta-analysis of alternative evidence sets.

| set | k | events | FE OR (95% CI) | FE_p | DL OR (95% CI) | DL_p | I2 | Bayes RE OR (95% CrI) |
|---|---|---|---|---|---|---|---|---|
| Li2007 all 22 (primary) | 22 | 5894 | 0.99 (0.94-1.05) | 0.803 | 0.66 (0.53-0.82) | 0.000 | 63.615 | 0.59 (0.40-0.80) |
| Li2007 without MAGIC | 21 | 4947 | 0.99 (0.94-1.05) | 0.775 | 0.54 (0.40-0.74) | 0.000 | 65.335 | 0.55 (0.37-0.75) |
| Small trials only (<5000) | 20 | 628 | 0.60 (0.51-0.72) | 0.000 | 0.57 (0.46-0.70) | 0.000 | 8.073 | 0.53 (0.36-0.69) |
| Large trials only (ISIS-4, MAGIC) | 2 | 5266 | 1.05 (0.99-1.11) | 0.094 | 1.05 (0.99-1.11) | 0.094 | 0.000 | 1.04 (0.65-1.63) |
| Pre-ISIS-4 (published <1995) | 11 | 312 | 0.65 (0.51-0.83) | 0.000 | 0.60 (0.44-0.82) | 0.001 | 7.147 | 0.56 (0.33-0.82) |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Table S3. Statins: robust MAP sensitivity analysis by observational evidence set.

| obs_set | k | ext_HR | compat_z | compat_p | rMAP_HR | rMAP_lo | rMAP_hi | rMAP_P_lt_1 | rMAP_weight_informative |
|---|---|---|---|---|---|---|---|---|---|
| primary obs set (5 estimates) | 5 | 0.712 | 0.940 | 0.347 | 0.945 | 0.622 | 1.191 | 0.767 | 0.790 |
| incl. Horwich composite outcome | 6 | 0.691 | 1.009 | 0.313 | 0.943 | 0.609 | 1.197 | 0.768 | 0.773 |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Table S4. Statins: RCT-only analysis on the published log hazard ratio and on crude log risk-ratio and log odds-ratio scales computed from arm-level deaths. CORONA arm sizes (2,514 rosuvastatin, 2,497 placebo) were verified against the full text of the primary report (Table 1) and agree with the CORONA economic evaluation (Lorgelly et al., 2010, Results and Table 1). Observational adjusted hazard ratios cannot be converted to these scales, so no borrowing analysis was done on them.

| Analysis | Risk ratio (95% CI) | Odds ratio (95% CI) | Hazard ratio (published) | Note |
|---|---|---|---|---|
| CORONA 2007 | 0.953 (0.875 to 1.037) | 0.933 (0.827 to 1.054) |  | arm sizes verified against the primary report (NEJM 2007, p.2253 and Table 1) and Lorgelly et al. 2010 (PMC2796144, Table 1) |
| GISSI-HF 2008 | 1.022 (0.932 to 1.120) | 1.031 (0.907 to 1.172) |  | verified against PubMed abstract |
| Pooled, common effect | 0.984 (0.924 to 1.048) | 0.978 (0.896 to 1.068) | 0.973 (0.904 to 1.047) |  |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Table S5. Prespecified verdicts against random-effects RCT-only, by scenario set (number of scenarios).

| set | method | harms | helps | no clear difference |
|---|---|---|---|---|
| main | Always borrow, α = 1 | 36 | 12 | 0 |
| main | Fixed power prior, α = 0.3 | 21 | 24 | 3 |
| main | KOTHA workflow (mean-based test) | 11 | 24 | 13 |
| main | KOTHA workflow (primary) | 10 | 29 | 9 |
| main | Normalized power prior | 18 | 28 | 2 |
| main | Robust MAP, w = 0.5 | 8 | 38 | 2 |
| underserved | Always borrow, α = 1 | 12 | 6 | 0 |
| underserved | Fixed power prior, α = 0.3 | 8 | 7 | 3 |
| underserved | KOTHA workflow (mean-based test) | 10 | 2 | 6 |
| underserved | KOTHA workflow (primary) | 10 | 3 | 5 |
| underserved | Normalized power prior | 8 | 8 | 2 |
| underserved | Robust MAP, w = 0.5 | 10 | 6 | 2 |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Table S6. Prespecified verdicts by whether borrowing was valid.

| set | method | valid | harms | helps | no clear difference |
|---|---|---|---|---|---|
| main | Always borrow, α = 1 | False | 36 | 0 | 0 |
| main | Always borrow, α = 1 | True | 0 | 12 | 0 |
| main | Fixed power prior, α = 0.3 | False | 21 | 12 | 3 |
| main | Fixed power prior, α = 0.3 | True | 0 | 12 | 0 |
| main | KOTHA workflow (mean-based test) | False | 11 | 12 | 13 |
| main | KOTHA workflow (mean-based test) | True | 0 | 12 | 0 |
| main | KOTHA workflow (primary) | False | 10 | 17 | 9 |
| main | KOTHA workflow (primary) | True | 0 | 12 | 0 |
| main | Normalized power prior | False | 18 | 16 | 2 |
| main | Normalized power prior | True | 0 | 12 | 0 |
| main | Robust MAP, w = 0.5 | False | 8 | 26 | 2 |
| main | Robust MAP, w = 0.5 | True | 0 | 12 | 0 |
| underserved | Always borrow, α = 1 | False | 12 | 0 | 0 |
| underserved | Always borrow, α = 1 | True | 0 | 6 | 0 |
| underserved | Fixed power prior, α = 0.3 | False | 6 | 3 | 3 |
| underserved | Fixed power prior, α = 0.3 | True | 2 | 4 | 0 |
| underserved | KOTHA workflow (mean-based test) | False | 8 | 0 | 4 |
| underserved | KOTHA workflow (mean-based test) | True | 2 | 2 | 2 |
| underserved | KOTHA workflow (primary) | False | 8 | 1 | 3 |
| underserved | KOTHA workflow (primary) | True | 2 | 2 | 2 |
| underserved | Normalized power prior | False | 6 | 4 | 2 |
| underserved | Normalized power prior | True | 2 | 4 | 0 |
| underserved | Robust MAP, w = 0.5 | False | 8 | 2 | 2 |
| underserved | Robust MAP, w = 0.5 | True | 2 | 4 | 0 |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Table S7. Decision performance of the KOTHA rule: proportion of replications in which borrowing occurred, and decision accuracy, by validity of borrowing.

| set | method | valid | p_borrow | decision_accuracy |
|---|---|---|---|---|
| main | KOTHA workflow (mean-based test) | False | 0.603 | 0.397 |
| main | KOTHA workflow (mean-based test) | True | 0.991 | 0.991 |
| main | KOTHA workflow (primary) | False | 0.760 | 0.240 |
| main | KOTHA workflow (primary) | True | 0.999 | 0.999 |
| underserved | KOTHA workflow (mean-based test) | False | 0.293 | 0.707 |
| underserved | KOTHA workflow (mean-based test) | True | 0.427 | 0.427 |
| underserved | KOTHA workflow (primary) | False | 0.387 | 0.613 |
| underserved | KOTHA workflow (primary) | True | 0.502 | 0.502 |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Table S8. Post hoc sensitivity analysis: random-effects and common-effect RCT-only comparators fitted to the same simulated datasets.

| set | method | max_type1 | mean_power_nonnull | min_coverage | median_coverage | mean_width | max_abs_bias |
|---|---|---|---|---|---|---|---|
| main | RCT-only (random effects) | 0.004 | 0.225 | 0.917 | 0.990 | 0.577 | 0.104 |
| main | RCT-only (common effect; post hoc) | 0.053 | 0.574 | 0.421 | 0.891 | 0.330 | 0.105 |
| underserved | RCT-only (random effects) | 0.002 | 0.482 | 0.004 | 0.996 | 0.392 | 0.403 |
| underserved | RCT-only (common effect; post hoc) | 0.051 | 0.753 | 0.000 | 0.916 | 0.185 | 0.404 |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Table S9. Post hoc sensitivity analysis: prespecified verdict rules applied with each RCT-only comparator as reference.

| reference | set | method | harms | helps | no clear difference |
|---|---|---|---|---|---|
| RCT-only (random effects) | main | Always borrow, α = 1 | 36 | 12 | 0 |
| RCT-only (random effects) | main | Fixed power prior, α = 0.3 | 21 | 24 | 3 |
| RCT-only (random effects) | main | KOTHA workflow (mean-based test) | 11 | 24 | 13 |
| RCT-only (random effects) | main | KOTHA workflow (primary) | 10 | 29 | 9 |
| RCT-only (random effects) | main | Normalized power prior | 18 | 28 | 2 |
| RCT-only (random effects) | main | Robust MAP, w = 0.5 | 8 | 38 | 2 |
| RCT-only (random effects) | underserved | Always borrow, α = 1 | 12 | 6 | 0 |
| RCT-only (random effects) | underserved | Fixed power prior, α = 0.3 | 8 | 7 | 3 |
| RCT-only (random effects) | underserved | KOTHA workflow (mean-based test) | 10 | 2 | 6 |
| RCT-only (random effects) | underserved | KOTHA workflow (primary) | 10 | 3 | 5 |
| RCT-only (random effects) | underserved | Normalized power prior | 8 | 8 | 2 |
| RCT-only (random effects) | underserved | Robust MAP, w = 0.5 | 10 | 6 | 2 |
| RCT-only (common effect; post hoc) | main | Always borrow, α = 1 | 36 | 12 | 0 |
| RCT-only (common effect; post hoc) | main | Fixed power prior, α = 0.3 | 21 | 24 | 3 |
| RCT-only (common effect; post hoc) | main | KOTHA workflow (mean-based test) | 11 | 24 | 13 |
| RCT-only (common effect; post hoc) | main | KOTHA workflow (primary) | 10 | 29 | 9 |
| RCT-only (common effect; post hoc) | main | Normalized power prior | 19 | 28 | 1 |
| RCT-only (common effect; post hoc) | main | Robust MAP, w = 0.5 | 8 | 37 | 3 |
| RCT-only (common effect; post hoc) | underserved | Always borrow, α = 1 | 12 | 6 | 0 |
| RCT-only (common effect; post hoc) | underserved | Fixed power prior, α = 0.3 | 8 | 7 | 3 |
| RCT-only (common effect; post hoc) | underserved | KOTHA workflow (mean-based test) | 10 | 2 | 6 |
| RCT-only (common effect; post hoc) | underserved | KOTHA workflow (primary) | 10 | 3 | 5 |
| RCT-only (common effect; post hoc) | underserved | Normalized power prior | 8 | 8 | 2 |
| RCT-only (common effect; post hoc) | underserved | Robust MAP, w = 0.5 | 10 | 6 | 2 |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Table S10. Two-world nonidentification example: mean estimate and bias of each method in two data-generating worlds that produce identical observable data (world A: no effect modification, observational bias -0.25; world B: effect modification -0.25, no bias).

| Method | Mean estimate | Bias, world A | Bias, world B | Sum of absolute biases |
|---|---|---|---|---|
| RCT-only | 0.004 | 0.004 | 0.254 | 0.258 |
| Fixed PP a=0.3 | -0.103 | -0.103 | 0.147 | 0.250 |
| Robust MAP w=0.5 | -0.053 | -0.053 | 0.197 | 0.250 |
| KOTHA without Stage C | -0.039 | -0.039 | 0.211 | 0.250 |
| KOTHA with Stage C | -0.039 | -0.039 | 0.211 | 0.250 |
| KOTHA with Stage C (NCO only) | -0.039 | -0.039 | 0.211 | 0.250 |
| Robust MAP + Stage C | -0.053 | -0.053 | 0.197 | 0.250 |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Table S11. Underrepresented-stratum scenarios: performance and prespecified verdict for every scenario and method.

| sub | theta0 | obs_bias | method | bias | rmse | coverage | rejection | width | verdict |
|---|---|---|---|---|---|---|---|---|---|
| U-a precision | -0.223 | 0.000 | Always borrow, α = 1 | 0.004 | 0.032 | 0.991 | 0.999 | 0.181 | helps |
| U-a precision | -0.223 | 0.000 | Fixed power prior, α = 0.3 | 0.007 | 0.038 | 0.996 | 0.992 | 0.245 | helps |
| U-a precision | -0.223 | 0.000 | KOTHA workflow (mean-based test) | 0.009 | 0.050 | 0.996 | 0.832 | 0.332 | no clear difference |
| U-a precision | -0.223 | 0.000 | KOTHA workflow (primary) | 0.009 | 0.050 | 0.996 | 0.832 | 0.332 | no clear difference |
| U-a precision | -0.223 | 0.000 | Normalized power prior | 0.006 | 0.035 | 0.998 | 0.995 | 0.224 | helps |
| U-a precision | -0.223 | 0.000 | Observational data only | -0.000 | 0.039 | 0.992 | 0.967 | 0.246 | helps |
| U-a precision | -0.223 | 0.000 | RCT-only (random effects) | 0.010 | 0.053 | 0.996 | 0.668 | 0.379 | reference |
| U-a precision | -0.223 | 0.000 | Robust MAP, w = 0.5 | 0.007 | 0.041 | 0.997 | 0.964 | 0.268 | helps |
| U-a precision | -0.223 | -0.100 | Always borrow, α = 1 | -0.058 | 0.068 | 0.826 | 1.000 | 0.198 | harms |
| U-a precision | -0.223 | -0.100 | Fixed power prior, α = 0.3 | -0.028 | 0.047 | 0.992 | 0.998 | 0.261 | helps |
| U-a precision | -0.223 | -0.100 | KOTHA workflow (mean-based test) | -0.001 | 0.051 | 0.995 | 0.850 | 0.339 | no clear difference |
| U-a precision | -0.223 | -0.100 | KOTHA workflow (primary) | -0.001 | 0.050 | 0.995 | 0.851 | 0.339 | no clear difference |
| U-a precision | -0.223 | -0.100 | Normalized power prior | -0.035 | 0.051 | 0.986 | 0.995 | 0.253 | no clear difference |
| U-a precision | -0.223 | -0.100 | Observational data only | -0.100 | 0.108 | 0.675 | 1.000 | 0.244 | harms |
| U-a precision | -0.223 | -0.100 | RCT-only (random effects) | 0.009 | 0.052 | 0.995 | 0.667 | 0.383 | reference |
| U-a precision | -0.223 | -0.100 | Robust MAP, w = 0.5 | -0.018 | 0.045 | 0.995 | 0.973 | 0.288 | helps |
| U-a precision | -0.223 | -0.250 | Always borrow, α = 1 | -0.192 | 0.199 | 0.108 | 1.000 | 0.242 | harms |
| U-a precision | -0.223 | -0.250 | Fixed power prior, α = 0.3 | -0.103 | 0.115 | 0.776 | 0.999 | 0.334 | harms |
| U-a precision | -0.223 | -0.250 | KOTHA workflow (mean-based test) | -0.003 | 0.060 | 0.996 | 0.766 | 0.362 | harms |
| U-a precision | -0.223 | -0.250 | KOTHA workflow (primary) | -0.009 | 0.061 | 0.996 | 0.810 | 0.362 | harms |
| U-a precision | -0.223 | -0.250 | Normalized power prior | -0.098 | 0.108 | 0.929 | 0.996 | 0.372 | harms |
| U-a precision | -0.223 | -0.250 | Observational data only | -0.251 | 0.254 | 0.006 | 1.000 | 0.241 | harms |
| U-a precision | -0.223 | -0.250 | RCT-only (random effects) | 0.006 | 0.050 | 0.999 | 0.702 | 0.375 | reference |
| U-a precision | -0.223 | -0.250 | Robust MAP, w = 0.5 | -0.051 | 0.071 | 0.975 | 0.935 | 0.386 | harms |
| U-a precision | 0.000 | 0.000 | Always borrow, α = 1 | 0.001 | 0.032 | 0.990 | 0.006 | 0.174 | helps |
| U-a precision | 0.000 | 0.000 | Fixed power prior, α = 0.3 | 0.001 | 0.037 | 0.999 | 0.001 | 0.236 | helps |
| U-a precision | 0.000 | 0.000 | KOTHA workflow (mean-based test) | 0.002 | 0.047 | 0.998 | 0.000 | 0.321 | no clear difference |
| U-a precision | 0.000 | 0.000 | KOTHA workflow (primary) | 0.002 | 0.047 | 0.998 | 0.000 | 0.321 | no clear difference |
| U-a precision | 0.000 | 0.000 | Normalized power prior | 0.001 | 0.034 | 0.998 | 0.002 | 0.215 | helps |
| U-a precision | 0.000 | 0.000 | Observational data only | 0.000 | 0.038 | 0.991 | 0.006 | 0.237 | helps |
| U-a precision | 0.000 | 0.000 | RCT-only (random effects) | 0.002 | 0.049 | 0.998 | 0.000 | 0.367 | reference |
| U-a precision | 0.000 | 0.000 | Robust MAP, w = 0.5 | 0.002 | 0.040 | 0.999 | 0.000 | 0.257 | helps |
| U-a precision | 0.000 | -0.100 | Always borrow, α = 1 | -0.059 | 0.068 | 0.803 | 0.197 | 0.191 | harms |
| U-a precision | 0.000 | -0.100 | Fixed power prior, α = 0.3 | -0.032 | 0.050 | 0.985 | 0.015 | 0.251 | no clear difference |
| U-a precision | 0.000 | -0.100 | KOTHA workflow (mean-based test) | -0.009 | 0.050 | 0.998 | 0.002 | 0.329 | no clear difference |
| U-a precision | 0.000 | -0.100 | KOTHA workflow (primary) | -0.009 | 0.050 | 0.998 | 0.002 | 0.329 | no clear difference |
| U-a precision | 0.000 | -0.100 | Normalized power prior | -0.040 | 0.054 | 0.968 | 0.032 | 0.241 | harms |
| U-a precision | 0.000 | -0.100 | Observational data only | -0.099 | 0.106 | 0.657 | 0.343 | 0.241 | harms |
| U-a precision | 0.000 | -0.100 | RCT-only (random effects) | -0.002 | 0.050 | 0.999 | 0.001 | 0.367 | reference |
| U-a precision | 0.000 | -0.100 | Robust MAP, w = 0.5 | -0.025 | 0.048 | 0.993 | 0.007 | 0.274 | no clear difference |
| U-a precision | 0.000 | -0.250 | Always borrow, α = 1 | -0.194 | 0.200 | 0.086 | 0.914 | 0.238 | harms |
| U-a precision | 0.000 | -0.250 | Fixed power prior, α = 0.3 | -0.108 | 0.118 | 0.724 | 0.276 | 0.327 | harms |
| U-a precision | 0.000 | -0.250 | KOTHA workflow (mean-based test) | -0.011 | 0.060 | 0.996 | 0.003 | 0.355 | harms |
| U-a precision | 0.000 | -0.250 | KOTHA workflow (primary) | -0.017 | 0.062 | 0.996 | 0.003 | 0.355 | harms |
| U-a precision | 0.000 | -0.250 | Normalized power prior | -0.102 | 0.112 | 0.903 | 0.097 | 0.364 | harms |
| U-a precision | 0.000 | -0.250 | Observational data only | -0.252 | 0.255 | 0.010 | 0.990 | 0.237 | harms |
| U-a precision | 0.000 | -0.250 | RCT-only (random effects) | -0.001 | 0.049 | 0.998 | 0.001 | 0.369 | reference |
| U-a precision | 0.000 | -0.250 | Robust MAP, w = 0.5 | -0.056 | 0.075 | 0.973 | 0.027 | 0.378 | harms |
| U-b mismatch | -0.223 | 0.000 | Always borrow, α = 1 | 0.001 | 0.034 | 0.987 | 1.000 | 0.186 | helps |
| U-b mismatch | -0.223 | 0.000 | Fixed power prior, α = 0.3 | 0.001 | 0.039 | 0.999 | 0.981 | 0.256 | helps |
| U-b mismatch | -0.223 | 0.000 | KOTHA workflow (mean-based test) | 0.001 | 0.042 | 0.998 | 0.953 | 0.282 | helps |
| U-b mismatch | -0.223 | 0.000 | KOTHA workflow (primary) | 0.001 | 0.042 | 0.998 | 0.953 | 0.282 | helps |
| U-b mismatch | -0.223 | 0.000 | Normalized power prior | 0.001 | 0.037 | 0.997 | 0.995 | 0.234 | helps |
| U-b mismatch | -0.223 | 0.000 | Observational data only | 0.000 | 0.041 | 0.990 | 0.961 | 0.245 | helps |
| U-b mismatch | -0.223 | 0.000 | RCT-only (random effects) | 0.001 | 0.055 | 0.996 | 0.613 | 0.409 | reference |
| U-b mismatch | -0.223 | 0.000 | Robust MAP, w = 0.5 | 0.001 | 0.042 | 0.998 | 0.953 | 0.282 | helps |
| U-b mismatch | -0.223 | -0.100 | Always borrow, α = 1 | -0.064 | 0.073 | 0.776 | 1.000 | 0.199 | harms |
| U-b mismatch | -0.223 | -0.100 | Fixed power prior, α = 0.3 | -0.035 | 0.053 | 0.982 | 0.998 | 0.269 | no clear difference |
| U-b mismatch | -0.223 | -0.100 | KOTHA workflow (mean-based test) | -0.024 | 0.054 | 0.990 | 0.937 | 0.298 | no clear difference |
| U-b mismatch | -0.223 | -0.100 | KOTHA workflow (primary) | -0.026 | 0.052 | 0.990 | 0.963 | 0.298 | helps |
| U-b mismatch | -0.223 | -0.100 | Normalized power prior | -0.043 | 0.057 | 0.966 | 0.997 | 0.258 | no clear difference |
| U-b mismatch | -0.223 | -0.100 | Observational data only | -0.100 | 0.107 | 0.649 | 1.000 | 0.243 | harms |
| U-b mismatch | -0.223 | -0.100 | RCT-only (random effects) | 0.001 | 0.056 | 0.999 | 0.620 | 0.408 | reference |
| U-b mismatch | -0.223 | -0.100 | Robust MAP, w = 0.5 | -0.026 | 0.051 | 0.990 | 0.965 | 0.299 | helps |
| U-b mismatch | -0.223 | -0.250 | Always borrow, α = 1 | -0.195 | 0.202 | 0.094 | 1.000 | 0.239 | harms |
| U-b mismatch | -0.223 | -0.250 | Fixed power prior, α = 0.3 | -0.114 | 0.124 | 0.740 | 0.999 | 0.339 | harms |
| U-b mismatch | -0.223 | -0.250 | KOTHA workflow (mean-based test) | -0.022 | 0.076 | 0.962 | 0.740 | 0.377 | harms |
| U-b mismatch | -0.223 | -0.250 | KOTHA workflow (primary) | -0.045 | 0.082 | 0.960 | 0.853 | 0.380 | harms |
| U-b mismatch | -0.223 | -0.250 | Normalized power prior | -0.111 | 0.120 | 0.885 | 0.994 | 0.375 | harms |
| U-b mismatch | -0.223 | -0.250 | Observational data only | -0.252 | 0.255 | 0.016 | 1.000 | 0.244 | harms |
| U-b mismatch | -0.223 | -0.250 | RCT-only (random effects) | 0.001 | 0.055 | 0.996 | 0.616 | 0.411 | reference |
| U-b mismatch | -0.223 | -0.250 | Robust MAP, w = 0.5 | -0.061 | 0.081 | 0.962 | 0.915 | 0.404 | harms |
| U-b mismatch | 0.000 | 0.000 | Always borrow, α = 1 | -0.000 | 0.032 | 0.993 | 0.003 | 0.181 | helps |
| U-b mismatch | 0.000 | 0.000 | Fixed power prior, α = 0.3 | 0.000 | 0.038 | 1.000 | 0.000 | 0.247 | helps |
| U-b mismatch | 0.000 | 0.000 | KOTHA workflow (mean-based test) | 0.000 | 0.041 | 0.998 | 0.001 | 0.273 | helps |
| U-b mismatch | 0.000 | 0.000 | KOTHA workflow (primary) | 0.000 | 0.041 | 0.999 | 0.001 | 0.273 | helps |
| U-b mismatch | 0.000 | 0.000 | Normalized power prior | 0.000 | 0.035 | 0.998 | 0.002 | 0.226 | helps |
| U-b mismatch | 0.000 | 0.000 | Observational data only | -0.000 | 0.038 | 0.993 | 0.004 | 0.238 | helps |
| U-b mismatch | 0.000 | 0.000 | RCT-only (random effects) | 0.001 | 0.054 | 0.997 | 0.001 | 0.395 | reference |
| U-b mismatch | 0.000 | 0.000 | Robust MAP, w = 0.5 | 0.000 | 0.041 | 0.999 | 0.001 | 0.273 | helps |
| U-b mismatch | 0.000 | -0.100 | Always borrow, α = 1 | -0.063 | 0.072 | 0.767 | 0.233 | 0.195 | harms |
| U-b mismatch | 0.000 | -0.100 | Fixed power prior, α = 0.3 | -0.034 | 0.051 | 0.986 | 0.014 | 0.261 | no clear difference |
| U-b mismatch | 0.000 | -0.100 | KOTHA workflow (mean-based test) | -0.023 | 0.051 | 0.992 | 0.007 | 0.289 | no clear difference |
| U-b mismatch | 0.000 | -0.100 | KOTHA workflow (primary) | -0.025 | 0.049 | 0.992 | 0.007 | 0.289 | no clear difference |
| U-b mismatch | 0.000 | -0.100 | Normalized power prior | -0.042 | 0.056 | 0.973 | 0.027 | 0.252 | harms |
| U-b mismatch | 0.000 | -0.100 | Observational data only | -0.101 | 0.108 | 0.631 | 0.369 | 0.239 | harms |
| U-b mismatch | 0.000 | -0.100 | RCT-only (random effects) | 0.002 | 0.052 | 0.998 | 0.001 | 0.394 | reference |
| U-b mismatch | 0.000 | -0.100 | Robust MAP, w = 0.5 | -0.025 | 0.049 | 0.993 | 0.007 | 0.289 | no clear difference |
| U-b mismatch | 0.000 | -0.250 | Always borrow, α = 1 | -0.194 | 0.200 | 0.088 | 0.912 | 0.238 | harms |
| U-b mismatch | 0.000 | -0.250 | Fixed power prior, α = 0.3 | -0.110 | 0.120 | 0.711 | 0.289 | 0.331 | harms |
| U-b mismatch | 0.000 | -0.250 | KOTHA workflow (mean-based test) | -0.022 | 0.072 | 0.970 | 0.029 | 0.361 | harms |
| U-b mismatch | 0.000 | -0.250 | KOTHA workflow (primary) | -0.045 | 0.080 | 0.967 | 0.032 | 0.366 | harms |
| U-b mismatch | 0.000 | -0.250 | Normalized power prior | -0.106 | 0.116 | 0.887 | 0.113 | 0.368 | harms |
| U-b mismatch | 0.000 | -0.250 | Observational data only | -0.251 | 0.254 | 0.010 | 0.990 | 0.239 | harms |
| U-b mismatch | 0.000 | -0.250 | RCT-only (random effects) | -0.000 | 0.052 | 0.997 | 0.002 | 0.390 | reference |
| U-b mismatch | 0.000 | -0.250 | Robust MAP, w = 0.5 | -0.059 | 0.078 | 0.968 | 0.032 | 0.388 | harms |
| U-c mismatch+HTE | -0.223 | 0.000 | Always borrow, α = 1 | 0.050 | 0.073 | 0.958 | 1.000 | 0.265 | helps |
| U-c mismatch+HTE | -0.223 | 0.000 | Fixed power prior, α = 0.3 | 0.172 | 0.189 | 0.865 | 1.000 | 0.435 | harms |
| U-c mismatch+HTE | -0.223 | 0.000 | KOTHA workflow (mean-based test) | 0.396 | 0.401 | 0.024 | 0.644 | 0.407 | harms |
| U-c mismatch+HTE | -0.223 | 0.000 | KOTHA workflow (primary) | 0.381 | 0.388 | 0.100 | 0.701 | 0.414 | harms |
| U-c mismatch+HTE | -0.223 | 0.000 | Normalized power prior | 0.233 | 0.242 | 0.867 | 0.995 | 0.525 | harms |
| U-c mismatch+HTE | -0.223 | 0.000 | Observational data only | 0.000 | 0.040 | 0.995 | 1.000 | 0.254 | helps |
| U-c mismatch+HTE | -0.223 | 0.000 | RCT-only (random effects) | 0.398 | 0.402 | 0.012 | 0.630 | 0.410 | reference |
| U-c mismatch+HTE | -0.223 | 0.000 | Robust MAP, w = 0.5 | 0.337 | 0.344 | 0.383 | 0.818 | 0.534 | harms |
| U-c mismatch+HTE | -0.223 | -0.100 | Always borrow, α = 1 | -0.057 | 0.077 | 0.874 | 1.000 | 0.263 | harms |
| U-c mismatch+HTE | -0.223 | -0.100 | Fixed power prior, α = 0.3 | 0.063 | 0.118 | 0.982 | 1.000 | 0.477 | helps |
| U-c mismatch+HTE | -0.223 | -0.100 | KOTHA workflow (mean-based test) | 0.403 | 0.407 | 0.008 | 0.626 | 0.408 | harms |
| U-c mismatch+HTE | -0.223 | -0.100 | KOTHA workflow (primary) | 0.400 | 0.404 | 0.029 | 0.638 | 0.411 | harms |
| U-c mismatch+HTE | -0.223 | -0.100 | Normalized power prior | 0.192 | 0.210 | 0.991 | 0.995 | 0.630 | helps |
| U-c mismatch+HTE | -0.223 | -0.100 | Observational data only | -0.099 | 0.107 | 0.701 | 1.000 | 0.255 | harms |
| U-c mismatch+HTE | -0.223 | -0.100 | RCT-only (random effects) | 0.403 | 0.407 | 0.008 | 0.623 | 0.408 | reference |
| U-c mismatch+HTE | -0.223 | -0.100 | Robust MAP, w = 0.5 | 0.358 | 0.364 | 0.617 | 0.723 | 0.600 | harms |
| U-c mismatch+HTE | -0.223 | -0.250 | Always borrow, α = 1 | -0.215 | 0.220 | 0.101 | 1.000 | 0.257 | harms |
| U-c mismatch+HTE | -0.223 | -0.250 | Fixed power prior, α = 0.3 | -0.113 | 0.154 | 0.829 | 1.000 | 0.490 | harms |
| U-c mismatch+HTE | -0.223 | -0.250 | KOTHA workflow (mean-based test) | 0.400 | 0.404 | 0.006 | 0.636 | 0.402 | harms |
| U-c mismatch+HTE | -0.223 | -0.250 | KOTHA workflow (primary) | 0.399 | 0.403 | 0.007 | 0.636 | 0.402 | harms |
| U-c mismatch+HTE | -0.223 | -0.250 | Normalized power prior | 0.106 | 0.166 | 1.000 | 0.996 | 0.770 | helps |
| U-c mismatch+HTE | -0.223 | -0.250 | Observational data only | -0.250 | 0.253 | 0.015 | 1.000 | 0.252 | harms |
| U-c mismatch+HTE | -0.223 | -0.250 | RCT-only (random effects) | 0.400 | 0.404 | 0.006 | 0.636 | 0.402 | reference |
| U-c mismatch+HTE | -0.223 | -0.250 | Robust MAP, w = 0.5 | 0.376 | 0.382 | 0.495 | 0.687 | 0.574 | harms |
| U-c mismatch+HTE | 0.000 | 0.000 | Always borrow, α = 1 | 0.046 | 0.069 | 0.973 | 0.998 | 0.259 | helps |
| U-c mismatch+HTE | 0.000 | 0.000 | Fixed power prior, α = 0.3 | 0.165 | 0.185 | 0.865 | 0.693 | 0.429 | harms |
| U-c mismatch+HTE | 0.000 | 0.000 | KOTHA workflow (mean-based test) | 0.397 | 0.401 | 0.012 | 0.003 | 0.392 | harms |
| U-c mismatch+HTE | 0.000 | 0.000 | KOTHA workflow (primary) | 0.385 | 0.391 | 0.056 | 0.010 | 0.399 | harms |
| U-c mismatch+HTE | 0.000 | 0.000 | Normalized power prior | 0.233 | 0.242 | 0.867 | 0.109 | 0.523 | harms |
| U-c mismatch+HTE | 0.000 | 0.000 | Observational data only | -0.001 | 0.039 | 0.997 | 1.000 | 0.247 | helps |
| U-c mismatch+HTE | 0.000 | 0.000 | RCT-only (random effects) | 0.398 | 0.402 | 0.005 | 0.002 | 0.393 | reference |
| U-c mismatch+HTE | 0.000 | 0.000 | Robust MAP, w = 0.5 | 0.341 | 0.347 | 0.362 | 0.011 | 0.528 | harms |
| U-c mismatch+HTE | 0.000 | -0.100 | Always borrow, α = 1 | -0.059 | 0.077 | 0.846 | 1.000 | 0.257 | harms |
| U-c mismatch+HTE | 0.000 | -0.100 | Fixed power prior, α = 0.3 | 0.059 | 0.115 | 0.991 | 0.857 | 0.467 | helps |
| U-c mismatch+HTE | 0.000 | -0.100 | KOTHA workflow (mean-based test) | 0.395 | 0.398 | 0.004 | 0.001 | 0.396 | harms |
| U-c mismatch+HTE | 0.000 | -0.100 | KOTHA workflow (primary) | 0.391 | 0.396 | 0.031 | 0.004 | 0.399 | harms |
| U-c mismatch+HTE | 0.000 | -0.100 | Normalized power prior | 0.186 | 0.205 | 0.999 | 0.126 | 0.618 | helps |
| U-c mismatch+HTE | 0.000 | -0.100 | Observational data only | -0.099 | 0.107 | 0.675 | 1.000 | 0.248 | harms |
| U-c mismatch+HTE | 0.000 | -0.100 | RCT-only (random effects) | 0.395 | 0.399 | 0.004 | 0.001 | 0.396 | reference |
| U-c mismatch+HTE | 0.000 | -0.100 | Robust MAP, w = 0.5 | 0.351 | 0.357 | 0.601 | 0.007 | 0.583 | harms |
| U-c mismatch+HTE | 0.000 | -0.250 | Always borrow, α = 1 | -0.220 | 0.224 | 0.089 | 1.000 | 0.251 | harms |
| U-c mismatch+HTE | 0.000 | -0.250 | Fixed power prior, α = 0.3 | -0.123 | 0.159 | 0.791 | 0.951 | 0.483 | harms |
| U-c mismatch+HTE | 0.000 | -0.250 | KOTHA workflow (mean-based test) | 0.399 | 0.403 | 0.006 | 0.001 | 0.394 | harms |
| U-c mismatch+HTE | 0.000 | -0.250 | KOTHA workflow (primary) | 0.399 | 0.403 | 0.007 | 0.001 | 0.394 | harms |
| U-c mismatch+HTE | 0.000 | -0.250 | Normalized power prior | 0.099 | 0.166 | 1.000 | 0.192 | 0.769 | helps |
| U-c mismatch+HTE | 0.000 | -0.250 | Observational data only | -0.252 | 0.255 | 0.014 | 1.000 | 0.248 | harms |
| U-c mismatch+HTE | 0.000 | -0.250 | RCT-only (random effects) | 0.399 | 0.403 | 0.006 | 0.001 | 0.394 | reference |
| U-c mismatch+HTE | 0.000 | -0.250 | Robust MAP, w = 0.5 | 0.378 | 0.383 | 0.455 | 0.003 | 0.556 | harms |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Table S12. Targeted validation of Stage C: prespecified verdicts against random-effects RCT-only by validity of borrowing (number of scenarios).

| method | valid | harms | helps | no clear difference |
|---|---|---|---|---|
| Fixed PP a=0.3 | False | 36 | 20 | 0 |
| Fixed PP a=0.3 | True | 4 | 12 | 0 |
| KOTHA with Stage C | False | 16 | 4 | 36 |
| KOTHA with Stage C | True | 8 | 8 | 0 |
| KOTHA with Stage C (NCO only) | False | 16 | 12 | 28 |
| KOTHA with Stage C (NCO only) | True | 8 | 8 | 0 |
| KOTHA without Stage C | False | 20 | 26 | 10 |
| KOTHA without Stage C | True | 7 | 9 | 0 |
| Robust MAP + Stage C | False | 16 | 4 | 36 |
| Robust MAP + Stage C | True | 4 | 12 | 0 |
| Robust MAP w=0.5 | False | 8 | 44 | 4 |
| Robust MAP w=0.5 | True | 4 | 12 | 0 |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Table S13. Prospective design illustration: patients required for 80% power by baseline risk.

| scenario | rate_per_100py | control_risk_3y | HR | abs_risk_reduction_3y_if_HR_constant | NNT_3y | required_events | required_N | power_at_existing_RCT_N |
|---|---|---|---|---|---|---|---|---|
| S1 lower-risk (RCT-type, pooled RCT rate) | 8.841 | 0.233 | 0.850 | 0.031 | 32.123 | 1188.666 | 5467.586 | 0.960 |
| S1 lower-risk (RCT-type, pooled RCT rate) | 8.841 | 0.233 | 0.900 | 0.021 | 48.506 | 2828.212 | 12701.946 | 0.682 |
| S2 community HF cohort (Go 2006 rate) | 13.949 | 0.342 | 0.850 | 0.043 | 23.457 | 1188.666 | 3707.193 | 0.995 |
| S2 community HF cohort (Go 2006 rate) | 13.949 | 0.342 | 0.900 | 0.028 | 35.559 | 2828.212 | 8625.435 | 0.840 |
| S3 advanced HF (Mozaffarian 2004 rate) | 27.554 | 0.562 | 0.850 | 0.058 | 17.314 | 1188.666 | 2227.676 | 1.000 |
| S3 advanced HF (Mozaffarian 2004 rate) | 27.554 | 0.562 | 0.900 | 0.038 | 26.523 | 2828.212 | 5202.585 | 0.967 |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Table S14. Prospective design illustration: precision and power for a prespecified subgroup.

| subgroup_share | subgroup_N | subgroup_events | se_logHR | CI_halfwidth_ratio_scale | power_HR0.85 |
|---|---|---|---|---|---|
| 0.100 | 958.500 | 511.446 | 0.088 | 1.189 | 0.451 |
| 0.250 | 2396.250 | 1278.615 | 0.056 | 1.116 | 0.828 |
| 1.000 | 9585.000 | 5114.460 | 0.028 | 1.056 | 1.000 |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Table S15. Worked prospective design example (illustrative): precision for the effect in stratum U by enrolment share, with stratum hazard ratio 0.85 and hazard ratio 0.85 or 0.97 in the remaining patients.

| HR_R | HR_U | delta_logHR | U_share | N_U | events_U | events_R | se_logHR_U | power_U | mdd_interaction_logHR | power_interaction |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.850 | 0.850 | 0.000 | 0.100 | 958.500 | 511.446 | 1875.421 | 0.088 | 0.451 | 0.280 | nan |
| 0.850 | 0.850 | 0.000 | 0.250 | 2396.250 | 1278.615 | 1562.851 | 0.056 | 0.828 | 0.211 | nan |
| 0.850 | 0.850 | 0.000 | 0.500 | 4792.500 | 2557.230 | 1041.900 | 0.040 | 0.984 | 0.206 | nan |
| 0.850 | 0.850 | 0.000 | 1.000 | 9585.000 | 5114.460 | 0.000 | 0.028 | 1.000 | nan | nan |
| 0.970 | 0.850 | -0.132 | 0.100 | 958.500 | 511.446 | 1983.266 | 0.088 | 0.451 | 0.278 | 0.265 |
| 0.970 | 0.850 | -0.132 | 0.250 | 2396.250 | 1278.615 | 1652.722 | 0.056 | 0.828 | 0.209 | 0.426 |
| 0.970 | 0.850 | -0.132 | 0.500 | 4792.500 | 2557.230 | 1101.815 | 0.040 | 0.984 | 0.202 | 0.449 |
| 0.970 | 0.850 | -0.132 | 1.000 | 9585.000 | 5114.460 | 0.000 | 0.028 | 1.000 | nan | nan |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Table S16. Worked prospective design example (illustrative): maximum event-equivalent contribution of discounted external evidence under a bias allowance, and the randomized stratum-U patients still required.

| b_max | alpha | external_event_equivalent | randomized_U_events_needed | randomized_U_N_needed |
|---|---|---|---|---|
| 0.000 | 0.000 | 0.000 | 1188.666 | 2227.676 |
| 0.000 | 0.250 | 67.611 | 1121.055 | 2100.967 |
| 0.000 | 0.500 | 135.221 | 1053.444 | 1974.258 |
| 0.000 | 1.000 | 270.443 | 918.223 | 1720.840 |
| 0.050 | 0.000 | 0.000 | 1188.666 | 2227.676 |
| 0.050 | 0.250 | 57.835 | 1130.831 | 2119.288 |
| 0.050 | 0.500 | 115.670 | 1072.996 | 2010.899 |
| 0.050 | 1.000 | 231.340 | 957.326 | 1794.122 |
| 0.100 | 0.000 | 0.000 | 1188.666 | 2227.676 |
| 0.100 | 0.250 | 40.338 | 1148.328 | 2152.079 |
| 0.100 | 0.500 | 80.676 | 1107.990 | 2076.482 |
| 0.100 | 1.000 | 161.352 | 1027.314 | 1925.287 |
| 0.250 | 0.000 | 0.000 | 1188.666 | 2227.676 |
| 0.250 | 0.250 | 12.938 | 1175.728 | 2203.429 |
| 0.250 | 0.500 | 25.876 | 1162.789 | 2179.181 |
| 0.250 | 1.000 | 51.753 | 1136.913 | 2130.686 |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Table S17. Magnesium: trial-level data (Li et al. 2007 dataset, metadat 1.6-0).

| study | year | e_treat | n_treat | e_ctrl | n_ctrl | large_trial | publication_note |
|---|---|---|---|---|---|---|---|
| Morton | 1984 | 1 | 40 | 2 | 36 | False | nan |
| Rasmussen | 1986 | 4 | 56 | 14 | 74 | False | nan |
| Smith | 1986 | 2 | 92 | 7 | 93 | False | nan |
| Abraham | 1987 | 1 | 48 | 1 | 46 | False | nan |
| Ceremuzynski | 1989 | 1 | 25 | 3 | 23 | False | nan |
| Shechter | 1990 | 1 | 50 | 9 | 53 | False | nan |
| Singh | 1990 | 6 | 81 | 11 | 81 | False | nan |
| Feldstedt | 1991 | 10 | 150 | 8 | 148 | False | nan |
| Shechter | 1991 | 2 | 21 | 4 | 25 | False | nan |
| Woods | 1992 | 90 | 1150 | 118 | 1150 | False | nan |
| Wu | 1992 | 5 | 125 | 12 | 102 | False | nan |
| Thogersen | 1995 | 4 | 130 | 8 | 122 | False | nan |
| Shechter | 1995 | 4 | 96 | 17 | 98 | False | nan |
| ISIS-4 | 1995 | 2216 | 29011 | 2103 | 29039 | True | nan |
| Bhargava | 1995 | 3 | 40 | 3 | 38 | False | nan |
| Urek | 1996 | 1 | 31 | 0 | 30 | False | nan |
| Raghu | 1999 | 6 | 169 | 18 | 181 | False | nan |
| MAGIC | 2000 | 475 | 3113 | 472 | 3100 | True | Primary report Lancet 2002;360:1189-96 (PMID 12401244); dataset lists 2000 |
| Gyamlani | 2000 | 2 | 50 | 10 | 50 | False | nan |
| Santoro | 2000 | 0 | 75 | 1 | 75 | False | nan |
| Zhu | 2002 | 101 | 1691 | 134 | 1488 | False | nan |
| Nakashima | 2004 | 1 | 89 | 3 | 91 | False | nan |
