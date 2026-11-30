# Response to the Editor and Reviewers

Manuscript: "The KOTHA Framework: A Simulation Study of Power-Prior Integration to Correct Structural Information Loss in RCT Meta-Analyses", revised as "When Should Observational Evidence Be Borrowed for Populations Underrepresented in Randomized Trials? A Decision Framework and Simulation Study".

I thank the Editor, the Associate Editor and both referees. Their comments led me to re-examine every input and analysis. Below I first describe corrections that I found myself during this re-examination, because they change the conclusions, and then respond to each comment. Section numbers refer to the revised manuscript.

## Corrections identified by the author

1. Statin trial deaths. The original analysis counted only deaths in the rosuvastatin arms of CORONA and GISSI-HF. The corrected total is {{st_deaths}} deaths ({{corona_d1}} and {{corona_d0}} in CORONA; {{gissi_d1}} and {{gissi_d0}} in GISSI-HF). The RCT-to-observational event-rate ratio of {{st_legacy_ratio}} in the original abstract was an artefact of this error and is withdrawn (Section 3.2).

2. Observational statin estimates. Most observational values in the original dataset did not match their sources. They were re-extracted from the PubMed abstracts; one cohort with a composite outcome is now used only in a sensitivity analysis (Section 2.4, Supplementary Table S1).

3. Magnesium evidence. The original analysis omitted MAGIC, which randomized {{magic_n}} high-risk patients and found no benefit. The revised analysis uses the {{mg_all_k}}-trial dataset of the Cochrane review by Li and colleagues, including MAGIC (Sections 2.4 and 3.1).

4. Simulation. The original simulation combined evidence by inflating variances in a DerSimonian–Laird synthesis, not by the power prior described in the text, and did not evaluate type I error. I wrote a new protocol, committed it before running any confirmatory simulation, and now compare all methods through one implementation (Section 2.5).

5. Word conversion. Some sentences in the original Word file were reordered around equations and bold text by my conversion script. The revised files are generated with native Word equations, and the text has been checked against the source.

As a result, the original claim that borrowing corrects structural information loss is not supported, and the revised manuscript does not make it.

## Referee 1

Comment: "The manuscript proposes KOTHA, a framework that uses counterfactual power simulation, Bayesian integration of randomized and observational evidence, and GRADE-compatible interpretation to assess whether selective enrollment and lower event rates may obscure treatment effects in RCT meta-analyses. Applications to two clinical examples and a simulation study suggest that appropriately discounted observational evidence may improve estimation and power, although the empirical conclusions remain uncertain and the findings depend on aggregate data, modeling assumptions, and the selected discounting parameter."

Response: I agree with each of the three dependencies the referee identifies, and the revision addresses them as follows.

Dependence on the discounting parameter. The fixed discount is no longer used for inference. Borrowing, when chosen, uses a robust mixture prior whose weight is updated by the data, and I report the fixed-weight analysis only as a sensitivity analysis together with the tipping point, the smallest weight at which a conclusion of benefit would be reached (Section 2.2, Stage E). In the statin example this weight was {{st_tip975}} under the random-effects model, and no weight reached it under the common-effect model (Section 3.2). In the simulation a fixed weight of 0.3 gave type I errors up to {{s_main_fpp_max_type1}} when borrowing was not justified (Section 3.3, Table 3). I state explicitly that the tipping point is not an optimal weight.

Dependence on modelling assumptions. I report random-effects and common-effect RCT models in both examples (Table 2) and added a post hoc common-effect comparator to the simulation, fitted to the same datasets (Section 2.5, Supplementary Tables S8 and S9). The RMSE-based conclusions did not change, but much of the power gained by borrowing was also achieved by a common-effect analysis of the trials alone (Section 3.3). For statins I also checked the RCT-only result on risk-ratio and odds-ratio scales (Supplementary Table S4).

Dependence on aggregate data. I agree that this is a fundamental limitation. The revised simulation shows that when excluded patients respond differently and observational studies are biased, no method using aggregate data recovered their effect (Section 3.4, Figure 5). I now state this as a limit of what borrowing can achieve and describe the trial needed instead (Sections 3.6 and 4.5). A constructive example shows that two data-generating worlds with different effects in the excluded patients produce identical aggregate data, so this is a failure of identification, not of a particular method (Sections 2.1 and 3.4, Supplementary Table S10).

Improvement in estimation and power. After correction, neither clinical example supports borrowing (Sections 3.1 and 3.2). The simulation shows benefit from borrowing only when the external evidence estimates the target effect, and harm otherwise (Section 3.3). A second prespecified simulation tested whether a credibility check using only observable information (negative-control outcomes and reported case mix) can separate these situations. It reduced borrowing from invalid sources from {{sc_k0_harm}} to {{sc_kc_harm}} of replications, but also reduced borrowing from valid sources from {{sc_k0_ben}} to {{sc_kc_ben}}, below the threshold set in the protocol, so its net benefit over the robust prior was not established (Section 3.5, Table 4, Figure 6).

## Referee 2

Comment: "Nice work. Congratulations and all the best."

Response: I thank the referee. I note, for transparency, that the revision corrects errors that changed the conclusions of the original submission, as described above.

## Associate Editor

Comment: "The author proposed a framework (KOTHA) using Bayesian borrowing for RCT meta-analyses. The framework seems quite comprehensive, but complex, the benefit (gain) from using the current Bayesian approaches is not clear."

Response: I agree that this needed to be shown rather than asserted, and I tested it. The answer is mixed, and I report it as such. I have kept this concern open rather than claiming it is resolved.

What was tested. I compared the workflow with RCT-only analysis, fixed and normalized power priors and the robust meta-analytic-predictive (MAP) prior in a prespecified simulation (Section 2.5). The workflow did not estimate effects more accurately or control error better than the robust prior alone (Section 3.3, Table 3); its estimation properties are those of the robust prior it uses. In a second prespecified simulation (Sections 2.6 and 3.5, Table 4, Figure 6), an observable credibility check reduced harmful borrowing but also gave up beneficial borrowing. Robust MAP gated by the same check, without the KOTHA information and conflict conditions, retained more valid borrowing ({{sc_rc_ben}} against {{sc_kc_ben}}), had slightly lower RMSE in valid low-information scenarios ({{sc_rc_rmse}} against {{sc_kc_rmse}}) and had the same maximum type I error ({{sc_rc_t1}}). The check also failed its prespecified guard for beneficial borrowing ({{sc_kc_ben1}} against 0.5). No estimator advantage and no net decision advantage of the workflow was established, and the Abstract, Results and Discussion say so.

What is actually added. The contribution is a protocol, not an estimator, and its components are existing methods (Section 1). It fixes the order in which four questions are answered and requires each answer to be reported: whether the trials contain enough information, whether they represent the target population, whether the external design is credible for the target estimand, and how much borrowing, if any, follows. It also requires the RCT-only result and the tipping point beside any borrowed result, and a description of the trial needed to close the gap (Sections 2.2 and 4.3). The statin example shows why the design judgement matters: the automated rule would have borrowed, because a two-trial conflict test could not detect a plausible bias, whereas the protocol records that the Mozaffarian estimate targets a different, as-treated estimand and why borrowing was not done (Sections 2.4 and 3.2). This is a gain in auditability, not a demonstrated gain in decisions.

How complexity is addressed. In this revision I removed the module names and coined terms, reduced the workflow to six plainly named stages in one figure (Figure 1), and defined each term at first use. I also implemented the workflow as open-source software (KOTHA {{sw_version}}, Sections 2.9 and 3.7), which runs in a web browser or as a Python package, records the estimand, the source of every estimate and the Stage C judgement, and always reports the RCT-only result first. I measured its implementation burden for one task under a protocol committed beforehand: it produced all {{swb_n_outputs}} prespecified outputs without analysis code, against {{swb_w2_lines}} lines for an equivalent R script, but required more entered fields ({{swb_w3_fields}} against {{swb_w2_fields}}). These are engineering counts by one validator; the protocol, the raw counts and all {{swn_total}} numerical comparisons behind the software, including the {{swn_fail}} outside their tolerances, are public (Data Availability). No study with users was done, so I make no claim that the software saves time or reduces errors. The software removes the need to write analysis code for the protocol (an engineering count from one validator, not a usability result); it does not change the statistical finding that no net benefit over robust MAP was demonstrated, so this concern remains open.

Comment: "The manuscript is difficult to read; some wordings are not commonly understood. The author is encouraged to revise the writing of the manuscript and illustrate the benefit if to use this complex framework."

Response: The manuscript has been rewritten in full. I removed the module names and coined terms of the original (for example "structural information loss" and "counterfactual power simulation"), define each statistical term at first use, and use one clinical question per example. The number of main figures was reduced to five and the main tables to three in the first rewrite, with detailed results moved to the Supplementary Material. The benefit, and its limits, are illustrated by the two corrected examples and by the simulation, as described in the previous response. Figures now number six and main tables four; the additions report the second simulation.

## Numbered comments in the attached review report

Comment 1: "real world treatment effect is different from RCTs due to several issues including treatment compliance, propensity for receiving the treatment etc. It's not clear how this is being accounted for and clarification on this would be helpful."

Response: I agree, and the revision no longer attributes the RCT–observational difference to one cause. Section 2.1 now separates low event rates, underrepresentation, effect modification, nonadherence and treatment switching, confounding by indication and selection, and nontransportability, and states what each implies. Nonadherence changes the estimand: trials estimate an intention-to-treat effect, whereas observational studies usually estimate the effect of treatment received, so the intercurrent-event strategy is now part of the target estimand (Section 2.1, Stage A in Figure 1). Confounding and selection, including the propensity to receive treatment, enter as a bias in the observational estimates. They are assessed in Stage C by a design-based judgement, which can use negative-control outcomes and reported case mix, together with a prior-data conflict test that is necessary but not sufficient (Section 2.2). The second simulation shows what such observable checks can and cannot achieve (Section 3.5). The statin example makes this concrete: the Mozaffarian estimate, checked against the full text, compares a time-varying, as-treated statin exposure within a trial of another drug, whereas CORONA and GISSI-HF report intention-to-treat contrasts; the manuscript states that these are different estimands, reports all four hazard ratios given in that paper, and shows that the choice among them leaves the statin conclusion unchanged (Section 2.4; Supplementary Section S2). The aggregate data used here cannot adjust for compliance or propensity at patient level; this is stated as a limitation, with individual-level data or randomized recruitment named as the remedy (Section 4.4).

Comment 2: "it would be helpful if the authors are able to bridge the relationship between module K and T so that a single optimal alpha can be used while describing the results from the analysis to regulatory agencies as well as in press release. Currently the approach is more in the sensitivity analysis framework."

Response: I examined this request carefully and conclude that a single optimal discount cannot be derived from aggregate data. The discount should offset the bias of the external evidence, and Section 2.1 now shows with a constructive example that this bias is not identified when the trials exclude the target patients: two worlds with different biases and different target effects produce identical data (Section 3.4, Supplementary Table S10). For normal summaries with known variances, the weight that minimizes mean squared error is $\alpha^{*}=V_E/(V_E+\beta^{2})$, where $V_E$ is the variance of the external estimate and $\beta$ its bias for the target effect (Section 2.2, Stage D); $\alpha^{*}$ is therefore identified only if $\beta$ is. The connection between the two former modules is therefore stated differently. Information sufficiency decides whether borrowing could matter; it does not set the weight (Section 2.2, Stage D). The weight is set by one prespecified analysis, a robust mixture prior with a fixed vague-component weight of 0.5, whose effective weight on the external evidence falls automatically when the trials disagree with it. This gives the single prespecified primary borrowing analysis that the referee asks for, while the tipping point and weight grid are reported as sensitivity analyses rather than used to choose a weight after seeing the results (Stage E). In the simulation, fixing the weight at 0.3 gave type I errors up to {{s_main_fpp_max_type1}} when borrowing was not justified (Table 3), which is why I do not recommend a fixed weight for regulatory or public statements.

Comment 3: "Regarding how it could be used for future studies, an example would certainly be helpful to the readers."

Response: Section 2.7 now gives the formulas and Section 3.6 a worked example for a heart failure trial targeting a higher-risk stratum: {{dp_Dreq}} deaths in that stratum would be required for a hazard ratio of 0.85, the power for the stratum effect is shown by enrolment share, and the maximum number of required events that discounted external evidence could replace is calculated under explicit bias allowances (Supplementary Tables S15 and S16). The example is labelled as illustrative. It shows that, in this case, the observational evidence could reduce but not replace randomized recruitment of the higher-risk patients.

Comment 4: "Would suggest to provide additional information on OIS and TSA in the main paper since it is used as part of module H."

Response: The optimal information size and the information fraction are now defined in the main text with their formula and the prespecified effect, together with the heterogeneity-adjusted required information size used in trial sequential analysis (Section 2.2, Stage B). The values for both examples are reported in Sections 3.1 and 3.2.

Comment 5: "There is typo in the introduction 2nd paragraph where the first sentence seems to belong to the end of the paragraph."

Response: This error came from the script that converted the manuscript to Word, which reordered sentences around equations and bold text. The Introduction has been rewritten, and the revised Word files are generated without that script and checked against the source text.

Comment 6: "In Figure 1, observational meta analysis should also feed into module T?"

Response: I agree. In the revised Figure 1, external evidence, including observational meta-analysis, is an input to the credibility assessment (Stage C) and, through it, to the borrowing decision and the borrowing analysis (Stage D); the RCT evidence feeds the information and relevance assessment (Stage B).

Comment 7: "There seems to be a typo in module T section 'I report the full grid to show sensitivity and use α = 0.3 as an illustrative moderate-discounting value without claiming it is universally optimal.[12], so thatfor numerical stability.'"

Response: This sentence was garbled by the same conversion error. The section has been rewritten (Section 2.3); the fixed weight of 0.3 is now used only in sensitivity analyses, and the text states that it is not an optimal value.

Comment 8: "In 'Module H: Guideline Interpretation' section for CI interpretation it mentions event rate ratios. It is not clear the ratio is of which events"

Response: The ratio in the original submission compared all-cause deaths in the statin trials with deaths in the observational cohorts, but it counted trial deaths in the rosuvastatin arms only. It is withdrawn. Section 3.2 now states the numerator, denominator and event definition of the corrected exploratory comparison (all-cause deaths in both trial arms per approximate person-time, against all-cause deaths per approximate person-time in the observational cohorts) and states that it is not an estimate of a treatment effect.

Comment 9: "Figure 3 Y axis scale needs to increase because the entire curve is not visible."

Response: The power curves are now in Figure 2, with a power axis from 0% to 100% so that every curve is fully visible. The forest plot in the revised Figure 3 was also widened so that no interval is truncated.

Comment 10: "The description under Figure 6 does not look accurate. 6A is not bias and RMSE."

Response: The referee is right. The original Figure 6 was replaced; the main simulation results are now in Figure 4, whose caption describes each panel as plotted, and the new Figure 6 shows the second simulation. Every caption was checked against its figure.
