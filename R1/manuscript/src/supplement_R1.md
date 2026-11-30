# Supplementary Material

When Should Observational Evidence Be Borrowed for Populations Underrepresented in Randomized Trials? A Decision Framework and Simulation Study

## S1. Corrections relative to the original submission

Three errors in the original submission changed its conclusions. First, the statin trial event count used deaths in the rosuvastatin arms only; the corrected count uses both arms ({{st_deaths}} deaths), and the event-rate ratio of {{st_legacy_ratio}} reported in the original abstract is withdrawn. Second, the magnesium evidence set omitted MAGIC, which randomized {{magic_n}} high-risk patients; the revised analysis uses the {{mg_all_k}}-trial set of Li et al. (2007). Third, the original simulation integrated observational evidence by inflating variances in a DerSimonian–Laird synthesis rather than by the power prior it described; all analyses now use a single implementation of each borrowing method, and the simulation was respecified and committed before it was run. In addition, most observational estimates in the original statin dataset did not match their sources and were re-extracted from the PubMed abstracts.

## S2. Source verification

Every input value was checked against the PubMed abstract of its source or, for magnesium, against the published dataset (metadat 1.6-0). Full texts were sought on 2026-11-22 through PubMed Central, Europe PMC and the publishers; no open-access copy was found for most articles, and publisher pages refused automated access. The full text of the Mozaffarian report, obtained by the author, was checked page by page: N, statin users (93 at baseline and 41 starting during follow-up), deaths, follow-up and exposure definition on pp. 1124–1125, and the competing hazard ratios in Table 2 and on p. 1127. The primary extraction is the propensity-stratified hazard ratio ({{mz_prim_in}}); the alternatives are model 1 ({{mz_m1_in}}), model 2 ({{mz_m2_in}}) and Cox adjustment for the propensity score ({{mz_ps_in}}). With each alternative the robust MAP hazard ratio was {{mz_m1_hr}}, {{mz_m2_hr}} and {{mz_ps_hr}}, and {{mz_rm_hr}} with the study omitted (primary {{mz_prim_hr}}). Arm-specific death counts are not reported and were not derived from the total. Values that do not appear in an abstract are labelled provisional (Table S1). The full text of the primary CORONA report, also obtained by the author, confirms {{cor_n}} randomized patients ({{cor_n1}} rosuvastatin, {{cor_n0}} placebo; p. 2253 and Table 1), {{cor_d1}} and {{cor_d0}} deaths from any cause (a secondary outcome; hazard ratio {{cor_hr}}, 95% CI {{cor_lo}}–{{cor_hi}}; Table 2), the median follow-up and analysis of all patients who received study drug with an unadjusted Cox model (p. 2253). The arm sizes also agree with a later report by the CORONA investigators (Lorgelly et al., 2010, Results and Table 1). The ledger records the identifier, outcome, numerator, denominator, follow-up, summary measure and verification status of each value.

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

{{SUPP_TABLES}}
