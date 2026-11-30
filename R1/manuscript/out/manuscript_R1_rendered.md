# When Should Observational Evidence Be Borrowed for Populations Underrepresented in Randomized Trials? A Decision Framework and Simulation Study

Running head: Borrowing for underrepresented populations

## Abstract

Patients rarely enrolled in randomized trials are often treated using trial results that may not describe them. Bayesian borrowing can add observational evidence about such patients, but whether this helps depends on whether the trials contain enough information, whether their population is relevant to the patients of interest, and whether the external evidence is credible. I present KOTHA, a workflow for conditional, partial borrowing anchored to randomized evidence; it is not a new estimator and uses a robust meta-analytic-predictive (MAP) prior when borrowing is chosen. I applied it to intravenous magnesium in myocardial infarction (22 trials, 5,894 deaths) and statins in heart failure (two trials, 2,788 deaths, after correcting a counting error in the original submission), and evaluated it in two prespecified simulations. Neither example supported borrowing; a statin benefit appeared only if observational studies received at least 91 percent of the weight of trial data. When borrowing was unjustified, a fixed discount raised the false-positive rate to 0.851, a robust MAP prior limited it to 0.107, and the automated workflow did not improve on that prior. A credibility check based on negative-control outcomes and reported case mix reduced borrowing from invalid sources from 0.564 to 0.039 but also reduced borrowing from valid sources from 0.764 to 0.488; robust MAP gated by the same check retained more (0.628), so no net benefit of the workflow was demonstrated. When excluded patients respond differently and observational studies are biased, aggregate data cannot identify their effect, and new randomized evidence is needed.

Keywords: Bayesian borrowing; robust meta-analytic-predictive prior; power prior; transportability; trial representativeness; simulation study

## 1. Introduction

For an older patient with heart failure and several comorbidities, a neutral pooled trial result raises a practical question: does it show that the treatment does not work for patients like this one, or only that the trials included too few of them? Randomized controlled trials (RCTs) provide the most credible estimates of treatment effects, but their eligibility criteria and recruitment practices often exclude older, multimorbid or higher-risk patients (Rothwell 2005; Kennedy-Martin et al. 2015). Clinicians who treat these patients must decide whether trial results apply to them. When pooled trials show no effect, a recurring argument is that the trials enrolled patients at too low a risk, or too few patients like those seen in practice, and that observational studies of broader populations reveal a benefit that the trials missed. Bayesian methods for borrowing external information, including power priors (Ibrahim and Chen 2000; Ibrahim et al. 2015), commensurate priors (Hobbs et al. 2011) and robust meta-analytic-predictive (MAP) priors (Neuenschwander et al. 2010; Schmidli et al. 2014), provide a formal way to combine the two sources, and their operating characteristics when external data are biased have been studied mainly for historical controls (Viele et al. 2014).

Two distinct questions are usually conflated in this argument. The first is information sufficiency: do the trials, as a set, contain enough events to detect a clinically relevant effect in the population they enrolled? Required-information-size and trial sequential methods answer this question (Pogue and Yusuf 1997; Brok et al. 2008; Wetterslev et al. 2009). The second is population relevance: does the trial population resemble the target population with respect to eligibility, baseline risk and effect modifiers? Methods for generalizability and transportability answer this second question (Cole and Stuart 2010; Stuart et al. 2011; Pearl and Bareinboim 2014; Dahabreh et al. 2020), and the GRADE approach treats it as indirectness (Guyatt et al. 2008; Guyatt et al. 2011). A low event rate does not by itself imply insufficient information, and a large overall sample does not by itself imply that a subgroup is represented.

Borrowing observational evidence can help only when the trials are deficient on at least one of these axes and the external evidence estimates the target effect. Observational estimates of drug effects are vulnerable to confounding by indication, healthy-user and adherer effects, immortal time, differences in treatment selection, outcome measurement and follow-up (Shrank et al. 2011; Hernán and Robins 2016). Systematic comparisons have found that observational and randomized estimates often agree on average but can differ substantially in individual comparisons (Concato et al. 2000; Anglemyer et al. 2014). Bias models (Turner et al. 2009) and hierarchical models for combining randomized and non-randomized evidence (Verde and Ohmann 2015; Efthimiou et al. 2017) address this by discounting or modelling the bias explicitly. Prior-data conflict diagnostics (Evans and Moshonov 2006) and robust mixture priors reduce the influence of external evidence that is statistically incompatible with the trials (Schmidli et al. 2014). However, statistical compatibility is not causal exchangeability: two biased estimates can agree, and a test with limited power will often fail to detect a relevant difference. Statistical discounting can limit the damage done by conflicting external evidence, but it cannot by itself establish that borrowing is justified.

The original submission proposed the KOTHA framework as a way to correct structural information loss in RCT meta-analyses. Re-analysis after review showed that this claim cannot be sustained. The heart failure example contained a counting error that created an apparent shortfall of trial events, the magnesium example omitted a large trial that directly enrolled high-risk patients, and the original simulation did not implement the power prior that it described. This revised article therefore asks a narrower question: when, and under which explicit judgements, should observational evidence be borrowed for patients underrepresented in randomized trials? The aim is conditional, partial use of external evidence anchored to randomized evidence, not a correction of the trials. Four questions are kept separate: whether the external evidence is credible for the target effect, which parameter it could inform (the treatment effect, baseline risk or prognostic information), how much of it should be borrowed, and what new evidence is needed if the target effect is not identified. The contribution of this revision is a protocol that answers these questions in a fixed order and reports each answer (Figure 1). It is not a new estimator, and none of its components is new in isolation: required information size, transportability reasoning, prior-data conflict checks, negative controls and the robust MAP prior are all existing methods, and the robust MAP prior is available in existing software (Weber et al. 2021). When borrowing is chosen, KOTHA uses that prior. The revision has three objectives, each tested rather than assumed. The first is to re-analyse two corrected clinical examples and show which judgements determine the borrowing decision. The second is to compare, in a prespecified simulation, RCT-only analysis, fixed and normalized power priors, a robust MAP prior and the KOTHA workflow, including scenarios in which borrowing is harmful. The third is to test, in a second prespecified simulation, whether an observable credibility assessment improves borrowing decisions beyond robust MAP combined with the same assessment. I do not claim that KOTHA estimates treatment effects more accurately than the robust MAP prior, and the second simulation did not show a net decision benefit. The value claimed for the protocol is narrower: it makes the reasons for borrowing, or for not borrowing, auditable, and it links an unresolved evidence gap to the trial that would close it.

Each of these judgements is also work. An analyst who wants to record the target estimand, the source of every estimate and a design-based credibility judgement beside a borrowing analysis must, with the software I examined, combine several programs and write code for the parts that none of them provides, and a protocol that is too laborious to follow will not be followed. I therefore implemented the workflow as open-source software that runs in a web browser or as a Python package, records each judgement with its source and always reports the trial-only result first. Its numerical agreement and implementation burden are evaluated here (Sections 2.9 and 3.7); its statistical properties are those of the methods it uses.

## 2. Methods

### 2.1 Target estimand

The workflow begins by stating the target population, the treatment contrast, the outcome, the follow-up period, the summary measure and the strategy for intercurrent events such as discontinuation or crossover. Two estimands are distinguished. The RCT estimand $\theta_R$ is the effect in the population that the trials enrolled. The target estimand $\theta_T$ is the effect in the patients for whom a decision is needed. If the target population contains a stratum $U$ that the trials excluded, with share $\pi_T$ and effect $\theta_U$, then $\theta_T=(1-\pi_T)\theta_R+\pi_T\theta_U$ on the chosen scale. Borrowing is relevant only when $\theta_T\neq\theta_R$ is plausible or when the trials are too small to estimate $\theta_R$ precisely.

Several mechanisms can make $\theta_T$ differ from what the trials estimate, and they have different remedies. Low baseline event rates reduce the number of events and therefore precision, but on a relative scale they do not by themselves change $\theta_R$. Underrepresentation of stratum $U$ changes $\theta_T$ only if the effect differs in $U$, that is, if there is effect modification, $\Delta=\theta_U-\theta_R\neq0$. Nonadherence and treatment switching change the intention-to-treat effect that trials estimate, whereas observational studies usually estimate the effect of treatment actually received, which is a different estimand; the intercurrent-event strategy must therefore be stated for both sources. Confounding by indication, healthy-adherer effects and selection add a bias $b$ to observational estimates. Nontransportability means that the trial effect does not carry over to the target population even after measured case mix is accounted for.

Three kinds of external parameter can be borrowed, under different assumptions. A treatment effect can be borrowed only if the external estimate is unbiased for the effect in the target population. A baseline risk is not a causal quantity; it informs absolute effects, information sufficiency and design, and requires only that the external population be prognostically comparable with the target. Prognostic associations, used for adjustment or design, require comparable measurement and case mix. In this paper only treatment effects are borrowed for inference; observational baseline risks are used only in the design illustration (Section 3.6). Randomization identifies $\theta_R$ for the trial population. It identifies $\theta_U$ only if the trials enrol stratum $U$; if they enrol few such patients, $\theta_U$ is identified but imprecisely estimated, which is a finite-sample problem. Aggregate observational estimates identify $\theta_O+b$, where $\theta_O$ is the effect in the observational case mix. Borrowing them for $\theta_T$ requires two further assumptions: that $b$ is negligible (conditional exchangeability given the adjustment set, positivity and consistency), and that $\theta_O=\theta_T$, because either the case mix matches or there is no effect modification (Cole and Stuart 2010; Dahabreh et al. 2020). A non-significant prior-data conflict test establishes neither assumption, because two estimates that share a bias can agree and a test with little power often misses a relevant difference. If the trials exclude $U$, the observable aggregate data depend on $\theta_U$ and $b$ only through $\theta_U+b$. Two data-generating worlds, one with $\Delta=0$ and $b=-0.25$ and one with $\Delta=-0.25$ and $b=0$, then give the same distribution of observable data, although their stratum-$U$ effects differ by 0.25 on the log odds ratio scale, and no estimator can be unbiased in both. This is mathematical nonidentification rather than a finite-sample failure, and it is the reason that transportability requires assumptions or data beyond outcome summaries (Pearl and Bareinboim 2014; Dahabreh et al. 2020). I verified it numerically (Section 3.4). The intervals reported below are Bayesian posterior (credible) intervals; their frequentist coverage was evaluated only in the simulations.

### 2.2 The KOTHA workflow

The workflow has six stages (Figure 1).

Stage A defines the target estimand as above.

Stage B assesses information sufficiency and population relevance separately. Information sufficiency is summarized by the information fraction, the ratio of observed events to the optimal information size (OIS) required to detect a prespecified clinically relevant effect with 80% power at two-sided $\alpha=0.05$. For a hazard ratio $\psi$ with 1:1 allocation, the OIS in events is

$$D=\frac{4\,(z_{1-\alpha/2}+z_{1-\beta})^{2}}{(\log\psi)^{2}}$$

(Schoenfeld 1983). For binary outcomes I used the diversity-adjusted required information size of trial sequential analysis (Wetterslev et al. 2009), with $D^2$ the diversity of the random-effects meta-analysis. The prespecified clinically relevant effects were a hazard ratio or odds ratio of 0.85, with 0.90 as a sensitivity value. Population relevance is a structured judgement based on eligibility criteria, baseline risk and known effect modifiers. With aggregate data it cannot be estimated; it can only be documented.

Stage C assesses the credibility of the external evidence. It has two parts: a design-based judgement of confounding, selection, adherence, measurement and follow-up, for which tools such as ROBINS-I can be used (Schünemann et al. 2019) and which can be informed by observable indicators such as negative-control outcomes, on which treatment should have no effect (Lipsitch et al. 2010), and the case mix reported by each source; and a statistical prior-data conflict test. The conflict test compares the RCT estimate with the predictive distribution implied by the external evidence:

$$p_{\mathrm{conflict}}=2\left[1-\Phi\left(\frac{|\hat\theta_R-m_E|}{\sqrt{v_R+V_E+T_E^{2}}}\right)\right],$$

where $\hat\theta_R$ and $v_R$ are the RCT pooled estimate and variance, $m_E$ and $V_E$ are the posterior mean and variance of the external mean effect, and $T_E^2$ is the posterior mean of the external between-study variance (Evans and Moshonov 2006; Schmidli et al. 2014). A large $p_{\mathrm{conflict}}$ is necessary but not sufficient for borrowing, because it does not show that the external evidence estimates $\theta_T$.

Stage D records the borrowing decision. External evidence is not borrowed when the trials are adequate on both axes of Stage B, when a conflict is detected ($p_{\mathrm{conflict}}<0.05$), or when Stage C judges the external design not credible for the target effect. Otherwise borrowing uses a robust MAP prior. The strength of borrowing is not derived from the information fraction. Information sufficiency determines whether borrowing could matter; the weight given to external evidence is set by the robust MAP mixture, which down-weights the informative component when the trials disagree with it, and is reported. A single optimal discount cannot be estimated from aggregate data, because the bias it should offset is not identified (Section 2.1). For normal summaries with known variances, the power-prior weight that minimizes the mean squared error of the pooled estimate for $\theta_T$ is $\alpha^{*}=V_E/(V_E+\beta^{2})$, where $V_E$ is the variance of the external estimate and $\beta$ its bias for $\theta_T$, arising from confounding or from effect modification. Because $\beta$ is not identified, neither is $\alpha^{*}$. The workflow therefore prespecifies one borrowing analysis, robust MAP with $w=0.5$, and reports the tipping point and a weight grid as sensitivity analyses instead of choosing a weight after seeing the results. In the confirmatory simulation, Stage C was represented only by the automated conflict test; a second prespecified simulation (Section 2.6) tested a design-based assessment that uses only observable information.

Stage E reports the RCT-only analysis and every borrowing analysis, together with the tipping point: the smallest fixed power-prior weight $\alpha$ at which the posterior probability of benefit exceeds 0.975 (or 0.95). The tipping point is reported as a measure of how much trust in the external evidence a conclusion requires; it is not an optimal or recommended $\alpha$.

Stage F states separate conclusions for the trial population and the target population and, when relevance is inadequate, describes the evidence gap and the trial size required to close it by risk group.

### 2.3 Statistical models

All analyses used normal approximations on the log scale. Let $y_j$ and $s_j$ be the estimate and standard error of trial $j$. The RCT-only model is the Bayesian random-effects model

$$y_j\mid\theta_j\sim N(\theta_j,s_j^{2}),\qquad \theta_j\sim N(\mu,\tau^{2}),\qquad \mu\sim N(0,10^{2}),\qquad \tau\sim\mathrm{HN}(0.5),$$

with a half-normal heterogeneity prior (Röver et al. 2021), evaluated by numerical integration over a 41-point grid for $\tau$ on $[0,2]$. A common-effect version fixed $\tau=0$. Because only two trials were available in each example, the random-effects posterior for $\mu$ is dominated by the heterogeneity prior; I therefore report both versions (Higgins et al. 2009) and interpret the common-effect version as the conventional frequentist analysis.

The external evidence was summarized by the same random-effects model applied to the external studies, giving the posterior mean $m_E$ and variance $V_E$ of their mean effect and the posterior mean $T_E^2$ of their heterogeneity. Three borrowing approaches used this summary. The fixed power prior (Ibrahim and Chen 2000; Duan et al. 2006) raises the external likelihood to a power $\alpha\in[0,1]$, which for a normal summary is equivalent to the prior

$$\mu\sim N\!\left(m_E,\;\frac{V_E+T_E^{2}}{\alpha}\right).$$

The normalized power prior (Duan et al. 2006; Neuenschwander et al. 2009) places a uniform prior on $\alpha$, evaluated on a 20-point grid on $[0.05,1]$, and lets the data update it. The robust MAP prior (Schmidli et al. 2014) is the two-component mixture

$$\mu\sim(1-w)\,N(m_E,V_E+T_E^{2})+w\,N(0,2^{2}),$$

with prior weight $w=0.5$ on the vague component in the primary analysis and 0.2 and 0.8 as sensitivity values. The posterior weight on the informative component measures how much the data support borrowing. A claim of benefit required a posterior probability of benefit greater than 0.975.

### 2.4 Clinical examples

The examples were the two cases in the original submission, re-extracted from primary sources. For intravenous magnesium in suspected acute myocardial infarction, the evidence set was the Cochrane review by Li and colleagues (Li et al. 2007), as distributed in the metadat R package (Viechtbauer 2010), which includes the ISIS-4 trial (ISIS-4 Collaborative Group 1995) and the MAGIC trial (Magnesium in Coronaries (MAGIC) Trial Investigators 2002). MAGIC randomized 6,213 high-risk patients and was omitted from the original submission. For borrowing, the two large trials (ISIS-4 and MAGIC) were treated as the definitive RCT evidence and the 20 smaller trials as external evidence, reflecting the historical debate about small-trial results (Teo et al. 1991; Egger and Smith 1995). The outcome was all-cause mortality and the summary measure the odds ratio.

For statins in chronic heart failure, the RCT evidence was CORONA (Kjekshus et al. 2007) and GISSI-HF (GISSI-HF Investigators 2008) (death from any cause, hazard ratio; in CORONA this was a secondary outcome, and its primary composite outcome was not used). The two hazard ratios are not exactly the same estimand: CORONA reports an unadjusted Cox estimate in patients who received study drug, and GISSI-HF a covariate-adjusted estimate in all randomized patients with a 95.5% CI; the trials also differ in age range, cause of heart failure and follow-up. The pooled RCT estimate is therefore a random-effects average of trial-level hazard ratios for assigned treatment, not the effect in one defined population. The original submission counted only the deaths in the rosuvastatin arms; the corrected analysis uses deaths in both arms. The external evidence was 5 adjusted observational estimates of all-cause mortality (Mozaffarian et al. 2004; Go et al. 2006; Foody et al. 2006; Anker et al. 2006); one further cohort (Horwich et al. 2004) reported death or urgent transplantation and was used only in a sensitivity analysis. All values were checked against PubMed abstracts and, for magnesium, the published dataset. The Mozaffarian and CORONA reports were also checked against their full texts, and the CORONA arm sizes agree with a later report by the CORONA investigators (Lorgelly et al. 2010); values that could not be checked beyond an abstract are marked provisional in the source ledger (Supplementary Table S1). The Mozaffarian estimate comes from a nonrandomized statin comparison within the PRAISE amlodipine trial, in which statin use was a time-varying, as-treated exposure, whereas CORONA and GISSI-HF report intention-to-treat contrasts of assigned treatment. The two designs therefore target different estimands, and a statistical compatibility check cannot show that they agree. Under the extraction rule (the estimate reported in the source abstract after the most extensive confounding control), I used the propensity-stratified hazard ratio (0.52, 95% CI 0.30–0.89). The same paper reports covariate-adjusted hazard ratios of 0.38 and 0.44 and a propensity-adjusted hazard ratio of 0.43 (Mozaffarian et al. 2004). Substituting each of these, or omitting the study, moved the robust MAP hazard ratio from 0.94 to between 0.95 and 0.95. The fixed power-prior weight at which the posterior probability of benefit exceeds 0.975 (0.91 in the primary analysis) was not reached for any alternative, even with full borrowing (Supplementary Section S2).

Because the two RCTs report hazard ratios, whereas crude odds ratios or risk ratios are the only alternatives computable from arm-level counts, I repeated the RCT-only statin analysis on the risk-ratio and odds-ratio scales. Observational adjusted hazard ratios cannot be converted to odds ratios without individual data, so no common-scale borrowing analysis was possible on those scales.

### 2.5 Simulation study

The simulation was designed and reported using the ADEMP structure (Burton et al. 2006; Morris et al. 2019), and the protocol was committed to the code repository before any confirmatory output was generated.

Aims. To estimate the benefits and harms of borrowing observational evidence when trials exclude part of the target population, the inflation of type I error caused by biased or incompatible external evidence, and the performance of the KOTHA decision rule.

Data-generating mechanisms. The target population had a represented stratum with control risk 0.10 and an underrepresented stratum $U$ with control risk 0.30 and target share $\pi_T=0.25$. The conditional log odds ratios were $\theta_R=\theta_0-\pi_T\Delta$ and $\theta_U=\theta_R+\Delta$, so that the target-population average effect equalled $\theta_0$. Four RCTs with 1:1 allocation enrolled only the represented stratum, with trial-level heterogeneity $N(0,0.05^2)$. Five observational cohorts of 5,000 patients per group had a share $\pi_O$ of stratum $U$, an additive bias $b$ and cohort-level heterogeneity $N(0,0.05^2)$; their standard errors were inflated by $\sqrt{1.5}$ to represent adjustment. The main factorial crossed $\theta_0\in\{\log 0.8,0\}$, $\Delta\in\{0,-0.4\}$, $b\in\{0,-0.10,-0.25\}$, $\pi_O\in\{0.25,0.60\}$ and RCT size $\in\{400,2500\}$ per arm, giving 48 scenarios. Borrowing was defined as valid when the expected external estimate equalled the target effect ($b=0$ and either $\Delta=0$ or $\pi_O=\pi_T$); 12 scenarios were valid and 36 invalid. A further 18 scenarios targeted the effect in stratum $U$ itself, with 2,500 patients per trial arm and cohorts reporting $U$-specific estimates: $U$ represented but sparse (10% of trial patients, $\Delta=0$), $U$ excluded with no effect modification, and $U$ excluded with $\Delta=-0.4$, each crossed with $\theta_0$ and $b$. Each scenario had 1,000 replications with seed 20261122 plus the scenario index.

Estimands. The target-population effect $\theta_0$ in the main set and $\theta_U$ in the underrepresented set.

Methods. Eight methods were prespecified: RCT-only (random effects); fixed power prior with $\alpha=0.3$; always borrow ($\alpha=1$); normalized power prior; robust MAP with $w=0.5$; the KOTHA workflow with the predictive conflict test (primary workflow); the KOTHA workflow with a conflict test based only on the external mean (secondary); and observational data only. In the KOTHA workflow, information was adequate when the information fraction for an odds ratio of 0.85 was at least 1, and relevance was adequate when the trials contained stratum $U$.

Performance measures. Bias, empirical standard error, root mean squared error (RMSE), coverage and width of the 95% credible interval, and rejection rate, defined as a posterior probability of benefit above 0.975 (type I error when the estimand was zero, power otherwise), each with Monte Carlo standard error (MCSE). Prespecified rules classified borrowing as helpful when its RMSE was lower than that of RCT-only by more than 2 MCSE with coverage at least 90% and type I error no greater than 5% plus 2 MCSE, and as harmful when its RMSE was higher by more than 2 MCSE, its type I error exceeded that limit, or its coverage was below 90%. No composite score was used.

Post hoc sensitivity analysis. After the confirmatory results were available, I added a common-effect RCT-only comparator ($\tau=0$) because the random-effects RCT-only comparator with four trials could be conservative and could exaggerate the apparent gains from borrowing. This comparator was fitted to exactly the same simulated datasets, regenerated from the stored seeds and checked against the stored random-effects estimates (maximum absolute difference below $10^{-9}$). The confirmatory protocol, methods and interpretation rules were not changed, and this analysis is labelled post hoc throughout.

### 2.6 Targeted validation of Stage C

The confirmatory results showed that the automated rule borrowed in most replications in which borrowing was invalid. I therefore prespecified a second simulation and committed its protocol to the code repository before generating any output. It tested whether a Stage C assessment based only on observable information reduces harmful borrowing without discarding beneficial borrowing. The data-generating model, methods and code of the confirmatory simulation were reused. In addition, each observational study reported a negative-control outcome estimate $z_i\sim N(\rho b,\,s_i^2+0.05^2)$, where $s_i$ is the standard error of its primary estimate and $\rho\in\{1,0.5\}$ is the share of the primary-outcome bias that the negative control captures, and the share of stratum-$U$ patients in its population. Stage C judged the external evidence credible when the 90% confidence interval of the pooled negative-control log odds ratio lay within $\pm0.10$ and the observational and target shares of stratum $U$ differed by at most 0.15. Stage C was not given $b$, $\Delta$ or the validity of borrowing. The factorial crossed $b\in\{0,-0.10,-0.25\}$, $\rho$, RCT size (200 or 2,500 per arm), $\theta_0\in\{\log 0.8,0\}$ and three population configurations, all with $\Delta=-0.4$: matched case mix ($\pi_O=\pi_T$; borrowing valid if $b=0$), mismatched case mix ($\pi_O=0.60$; never valid), and a target stratum $U$ forming 10% of trial patients, with observational studies reporting $U$ only (valid if $b=0$). This gave 72 scenarios with 1,000 replications each. I compared RCT-only analysis, the fixed power prior with $\alpha=0.3$, robust MAP alone, the KOTHA rule without Stage C and the KOTHA rule with Stage C; secondary comparators were the rule with the negative-control condition only and robust MAP gated by Stage C alone. Besides the confirmatory performance measures and verdict rules, I prespecified the frequency of borrowing when it was valid (beneficial borrowing) and when it was invalid (harmful borrowing). So that a rule that never borrows could not appear successful, Stage C was to be credited only if it reduced harmful borrowing while keeping beneficial borrowing at 0.5 or more when $\rho=1$.

### 2.7 Prospective design illustration

To illustrate Stage F, I calculated the number of patients required for a new heart failure trial to have 80% power for hazard ratios of 0.85 and 0.90 at three baseline risks, and the power available for a prespecified subgroup forming 10%, 25% or 100% of such a trial. I also worked through a design whose target estimand is the effect in a higher-risk stratum $U$, advanced heart failure, with a death rate of 27.6 per 100 person-years in the corrected observational data against 8.8 in the trials. With 1:1 allocation, the events required in $U$ for a hazard ratio $\psi_U$ are $D_U=4(z_{1-\alpha/2}+z_{1-\beta})^2/(\log\psi_U)^2$. With $d_U$ and $d_R$ observed events, the standard error of the stratum log hazard ratio is $2/\sqrt{d_U}$ and that of the interaction $\Delta$ is $\sqrt{4/d_U+4/d_R}$. If external evidence with posterior variance $V_E$ is borrowed with weight $\alpha$ under a bias allowance $b_{\max}$, it contributes at most the information $I_E=\alpha/(V_E+b_{\max}^2)$, equivalent to $4I_E$ events, so the randomized events still required in $U$ are $\max(0,\,D_U-4I_E)$. This bound holds only if the remaining bias lies within $b_{\max}$. These calculations illustrate how an evidence gap can be stated; they are not validated recommendations for a specific trial.

### 2.8 Software and reproducibility

Analyses used Python 3.10 with NumPy, SciPy and pandas. Every number in this article is read from a machine-generated numerical ledger produced by the analysis code. Code, derived data, the source-verification ledger and checksums are available as described under Data Availability.

The workflow is also available as open-source software, KOTHA version 0.2.0rc1 (Onishi 2026), described in Section 2.9; where to obtain it is stated under Data Availability.

### 2.9 Software implementation and evaluation

KOTHA implements the workflow of Section 2.2 with the computation engine used for every analysis in this article (Section 2.3). The same engine runs in two ways: in a web browser, through a WebAssembly build of Python (Pyodide), so that a static web page performs the computation on the user's own computer; and as a Python package with a programming interface and a command-line tool for scripted or archived re-runs. A job file holds all inputs. The browser can export it for a local run and re-import the result, which is then verified by recomputation. Only aggregate estimates are accepted. Inputs that record human judgements (the target estimand, the estimand and provenance of each source, and the Stage C judgement with its reasons, uncertainty, assessor and date) are stored separately from the statistical diagnostics; the software computes the diagnostics but never turns them into a credibility verdict, and without a recorded Stage C judgement the result is labelled exploratory. The RCT-only result is always reported first, followed by the borrowing analyses, the tipping weight and a machine-readable record with hashes of the inputs and results.

Numerical validation compared the package, with prespecified absolute tolerances, against an independent hand-coded reference, an adaptive-quadrature reference without the bounded grid for $\tau$, and the R packages metafor, bayesmeta and RBesT (Viechtbauer 2010; Röver 2020; Weber et al. 2021), in 11 cases: the two clinical examples, two synthetic examples and seven edge cases. The RBesT comparison concerned the robust MAP mixture weights with $\tau$ fixed at 0. The browser build was compared with the Python engine and with the values reported in this article. Implementation burden was measured under a protocol committed before any measurement, for one task: the statin example with 15 prespecified outputs, comprising the RCT-only analysis, the external summary, the conflict diagnostic, the power-prior and robust MAP analyses, the tipping weight, the recorded target estimand, per-source provenance, the Stage C record, the RCT-only-first and exploratory labels, a machine-readable export, integrity hashes and a report. Four workflows were compared: existing R packages (RBesT and bayesmeta) using native functions only, an R script written by the validator to produce all outputs, KOTHA in the browser and KOTHA from the command line. For each, the lines of analysis code written (excluding blank lines and comments), the fields entered by the user, the initial setup steps and the outputs produced were counted. These are engineering counts by one validator who took part in the development; no study with human participants was performed.

## 3. Results

### 3.1 Magnesium in acute myocardial infarction

The corrected evidence set contained 22 trials with 5,894 deaths (Table 1). The common-effect pooled odds ratio was 0.99 (95% confidence interval 0.94 to 1.05), whereas the DerSimonian–Laird random-effects estimate (DerSimonian and Laird 1986) was 0.66 (0.53 to 0.82), with $I^2$ = 64% (Supplementary Table S2). The 20 small trials (628 deaths) gave a common-effect odds ratio of 0.60 (0.51 to 0.72), and the two large trials (5,266 deaths) gave 1.05 (0.99 to 1.11). MAGIC enrolled patients selected for high risk, 475 of 3,113 and 472 of 3,100 of whom died, and found no benefit (Magnesium in Coronaries (MAGIC) Trial Investigators 2002). Excluding MAGIC moved the random-effects estimate to 0.54 (0.40 to 0.74).

In Stage B, the two large trials alone contained 4.04 times the events required to detect an odds ratio of 0.85 (Figure 2). The diversity-adjusted information fraction of the full set was 0.30 because the diversity $D^2$ = 0.94 was very large; this reflects the conflict between small and large trials rather than a lack of events. Because MAGIC directly randomized the high-risk patients for whom a missed benefit had been suggested, population relevance was judged adequate, and the workflow concluded that no borrowing was indicated. The predictive conflict test gave $p_{\mathrm{conflict}}$ = 0.11; the test based only on the external mean gave 0.012. Under the random-effects model the RCT-only odds ratio was 1.04 (95% credible interval 0.65 to 1.63) and the robust MAP sensitivity analysis gave 1.01 (0.52 to 1.37), with posterior weight 0.55 on the informative component (Table 2, Figure 3). Under the common-effect model the RCT-only estimate was 1.05 (0.99 to 1.11) and every borrowing method gave a similar result. A benefit could be claimed only with $\alpha$ of at least 0.77 in the random-effects model (Supplementary Figure S1), that is, by treating the small trials as almost as credible as the large ones.

### 3.2 Statins in chronic heart failure

After correction, the two trials contained 2,788 deaths: 728 and 759 in the rosuvastatin and placebo arms of CORONA and 657 and 644 in GISSI-HF (Table 1). The original submission counted only the rosuvastatin-arm deaths, which produced an RCT-to-observational event-rate ratio of 0.51. That ratio is withdrawn. A corrected, exploratory comparison of crude death rates, defined as all-cause deaths in both arms of the two trials, or in the observational cohorts, divided by approximate person-time (participants multiplied by reported follow-up), gave 8.8 versus 14.3 deaths per 100 person-years (ratio 0.62; Supplementary Figure S2); the observational cohorts differ in definition and follow-up, so this ratio describes case mix and is not an estimate of bias.

In Stage B, the trials contained 2.35 times the events required for a hazard ratio of 0.85 (1,189 events) and 0.99 times those required for 0.90 (2,828 events). Information was therefore adequate for the prespecified effect. Population relevance was judged inadequate because the trials enrolled patients at lower mortality risk than community cohorts and CORONA was restricted to older patients with ischaemic disease. The common-effect pooled hazard ratio was 0.97 (0.90 to 1.05; $p$ = 0.46). The pooled observational hazard ratio was 0.75 (0.69 to 0.82; $I^2$ = 71%).

The automated part of the workflow did not detect a conflict ($p_{\mathrm{conflict}}$ = 0.35 with random-effects RCT synthesis and 0.23 with common-effect synthesis), so the prespecified rule would have allowed robust MAP borrowing. In Stage C, however, I judged the observational estimates not credible for the target effect: a 25% reduction in mortality is implausibly large relative to the randomized evidence, and observational statin studies are particularly vulnerable to healthy-user and adherer bias (Shrank et al. 2011). A conflict test with two trials has little power, and the mean-based test, which ignores between-study variation in the external evidence, did indicate conflict ($p$ = 0.014 with common-effect synthesis). The absence of a detected statistical conflict therefore did not establish that the cohorts estimate the same causal effect. The RCT-only analysis is primary and robust MAP is a sensitivity analysis.

Under the common-effect model the RCT-only hazard ratio was 0.97 (0.90 to 1.05) with a posterior probability of benefit of 0.77; the robust MAP sensitivity analysis gave 0.97 (0.90 to 1.04; probability 0.81) (Table 2, Figure 3). Under the random-effects model, the RCT-only interval was wide (0.62 to 1.54) because two trials provide almost no information about heterogeneity, and robust MAP gave 0.94 (0.62 to 1.19; probability 0.77). A posterior probability of benefit above 0.975 required a fixed power-prior weight of at least 0.91 in the random-effects model (0.95 required 0.70); in the common-effect model no $\alpha\le 1$ reached 0.975 (probability 0.94 at $\alpha$ = 1) (Supplementary Figure S1). Adding the sensitivity-only cohort changed the robust MAP estimate to 0.94 (Supplementary Table S3). The RCT-only conclusion was unchanged on the crude risk-ratio scale (0.98, 0.92 to 1.05) and odds-ratio scale (0.98, 0.90 to 1.07) (Supplementary Table S4); these scales could not be used for borrowing.

### 3.3 Simulation: main factorial

Figure 4 and Table 3 summarize the 48 main scenarios. When borrowing was not valid, methods that borrow a fixed amount had large type I errors: up to 0.851 for the fixed power prior with $\alpha$ = 0.3 and 1.000 for always borrowing. The normalized power prior reached 0.427. The robust MAP prior and the KOTHA workflow each had a maximum type I error of 0.107, which occurred with substantial observational bias ($b$ = -0.25); their minimum coverages were 0.893 and 0.888. The random-effects RCT-only analysis had a maximum type I error of 0.004 and minimum coverage of 0.917.

Under the prespecified rules, robust MAP borrowing helped in 38 and harmed in 8 of the 48 scenarios; the KOTHA workflow helped in 29 and harmed in 10, the normalized power prior helped in 28 and harmed in 18, and always borrowing harmed in 36 (Supplementary Tables S5 and S6; Supplementary Figure S3). The KOTHA workflow therefore did not improve on robust MAP. Its decision rule borrowed in 100% of replications when borrowing was valid but also in 76% when it was not (Supplementary Table S7), because the automated conflict test could not detect moderate bias or a mismatch in case mix. Mean power across valid non-null scenarios was 0.275 for random-effects RCT-only, 0.648 for robust MAP and 0.648 for the KOTHA workflow.

The post hoc common-effect RCT-only comparator, fitted to the same datasets, had a maximum type I error of 0.053 (MCSE 0.007) and mean power across valid non-null scenarios of 0.622, close to robust MAP, with narrower intervals than the random-effects comparator (mean width 0.33 versus 0.58). Its coverage of the target effect fell below 90% in 24 scenarios, all with effect modification, and was as low as 0.421, because it reports the trial-population effect with false precision (Supplementary Table S8). Median RMSE was 0.117 for both RCT-only comparators. Against the common-effect comparator, robust MAP helped in 37 and harmed in 8 scenarios, and the KOTHA workflow helped in 29 and harmed in 10 (Supplementary Table S9). Thus the RMSE-based verdicts did not depend on the choice of RCT-only comparator, but much of the apparent power gain from borrowing did: a common-effect analysis of the trials alone achieved similar power without external data.

### 3.4 Simulation: underrepresented stratum

Figure 5 shows the 18 scenarios targeting the effect in stratum $U$. When $U$ was represented in the trials, or excluded but without effect modification, RCT-only analysis was approximately unbiased, and borrowing unbiased external evidence improved precision. When $U$ was excluded and its effect differed, RCT-only analysis was biased by 0.40 on the log odds ratio scale with coverage as low as 0.004. Robust MAP reduced this bias only to between 0.34 and 0.38, and the KOTHA workflow, which rarely borrowed in these scenarios, to between 0.38 and 0.40. When the observational studies were also biased, the smallest absolute bias of any method, 0.06, arose from the cancellation of opposite errors rather than from identification. In the two-world example of Section 2.1, the two worlds generated identical datasets in all 1,000 paired replications, so every method gave the same estimates in both. The sum of the absolute biases in the two worlds was 0.250 for robust MAP and 0.258 for RCT-only; it cannot be smaller than the 0.25 difference between the two targets, so no method was approximately unbiased in both worlds (Supplementary Table S10). In this example the observational standard errors were computed at the observed association; the confirmatory generator computes them at the causal effect, which changes them by at most 2.9%. Across the 18 scenarios, robust MAP helped in 6 and harmed in 10, and the KOTHA workflow helped in 3 and harmed in 10 (Supplementary Table S11; Supplementary Figure S4).

### 3.5 Simulation: targeted validation of Stage C

Table 4 and Figure 6 summarize the 72 Stage C scenarios. The KOTHA rule without Stage C borrowed in 0.564 of replications in which borrowing was invalid and in 0.764 of those in which it was valid. Adding Stage C reduced harmful borrowing to 0.039 (0.154 with the negative-control condition alone), and the maximum type I error fell from 0.033 to 0.001. Stage C also reduced beneficial borrowing, to 0.488 (0.490 when the negative control captured all of the bias), which is below the prespecified threshold of 0.5; the main reason was that the negative-control test had limited power to establish equivalence. In valid scenarios with small trials, where refusing to borrow costs precision, the mean RMSE was 0.280 for RCT-only, 0.156 for robust MAP, 0.177 for the rule without Stage C and 0.221 for the rule with Stage C. Robust MAP alone combined the external evidence in every replication by construction but discounted conflicting evidence adaptively; its maximum type I error in this study was 0.033. Under the prespecified verdict rules, the rule with Stage C helped in 8 and harmed in 8 of the valid scenarios, against 12 and 4 for robust MAP; in invalid scenarios it harmed in 16 and robust MAP in 8 (Supplementary Table S12). These harms occurred in the stratum-$U$ configuration, in which RCT-only coverage of the stratum effect was also poor. Several apparent RMSE gains from borrowing invalid evidence arose because the bias of the external evidence partly offset the bias of the trials for the target effect, which is not a reliable basis for borrowing. Harmful and beneficial borrowing here mean borrowing in scenarios in which the borrowing assumptions were violated or held; borrowing from an invalid source did not always increase error. At the scenario level, under the prespecified verdict rules, robust MAP alone was judged harmful in 8 and helpful in 44 of the invalid scenarios, and the KOTHA rule with Stage C in 16 and 4. Every one of the latter harms was a coverage failure that RCT-only analysis shared, in scenarios whose target was an excluded stratum with a different effect; it reflects nonidentification rather than borrowing. Robust MAP gated by the same check, without the information and conflict conditions of the KOTHA rule, borrowed in 0.057 of invalid and 0.628 of valid replications, with a maximum type I error of 0.001 and a mean RMSE of 0.211 in valid scenarios with small trials. Most of the reduction in harmful borrowing is therefore attributable to the observable check itself; the additional conditions of the KOTHA rule reduced harmful borrowing slightly further at the cost of beneficial borrowing. By the prespecified criterion, Stage C reduced harmful borrowing, but no net benefit over robust MAP, with or without the same check, was demonstrated.

### 3.6 Prospective design illustration

The calculations in this section are hypothetical and illustrate the formulas of Section 2.7; they are not a validated design method. A new heart failure trial would need about 5,468 patients to have 80% power for a hazard ratio of 0.85 at the pooled RCT death rate, but about 2,228 at the death rate of the advanced heart failure cohort (Supplementary Table S13). In a trial of 9,585 patients, a prespecified subgroup forming 10% of patients would have power of only 0.45 for the same effect, and one forming 25% would have 0.83 (Supplementary Table S14). In the worked design example, 1,189 deaths in stratum $U$, about 2,228 patients, would be needed for 80% power to detect a hazard ratio of 0.85 in that stratum. In a trial of 9,585 patients, enrolling 10% of patients from $U$ would give power of 0.45 for the stratum effect, 25% would give 0.83 and 50% would give 0.98. Even with half the trial from $U$, the interaction detectable with 80% power would be 0.20 on the log hazard ratio scale, so a trial powered for the stratum effect is not powered to show that the effect differs (Supplementary Table S15). Because of between-study heterogeneity, the pooled observational statin evidence had a posterior variance of 0.0148. Even full borrowing without bias would therefore replace only about 270 of the 1,189 required events, and a bias allowance of 0.10 would cap the contribution at 161 events (Supplementary Table S16). In this illustrative case, external evidence could reduce but not replace randomized recruitment from stratum $U$, and the reduction depends on the assumed bias allowance. Statements of this kind are the output of Stage F when relevance is inadequate.

### 3.7 Software evaluation

Of 4,477 prespecified numerical comparisons on Linux, 13 fell outside their tolerance. The package agreed with the hand-coded reference in all 1,331 comparisons and with metafor in all 33, and the browser build agreed with the Python engine and with the values reported in this article in all 1,386 comparisons across 6 browser profiles, two of them emulated mobile devices. The discrepancies were 9 of 264 robust MAP weight comparisons with RBesT, 2 of 132 comparisons with bayesmeta and 2 of 1,331 comparisons with the adaptive-quadrature reference. The adaptive-quadrature discrepancies occurred in an extreme edge case in which the grid bounded at $\tau=2$ truncates the heterogeneity posterior. They are reported, not removed. The comparisons were made on the release candidate before third-party licence notices were added; the computation engine is byte-identical in the released version. In both the Python package and the browser, edited or internally inconsistent result files were rejected on import, except a consistently recomputed change to the Stage C judgement, which is detected only when the original job file is supplied. Agreement on recomputation does not show who produced a file or whether the analysis is causally valid. In the browsers tested, the web application made only requests to the site that served it, sent no analysis data and left nothing in browser storage after use; this was checked on Linux and on the public site, not for every browser or deployment.

For the benchmark task, the existing R packages produced 3 of the 15 outputs with 19 lines of analysis code, and the validator-written R script produced all 15 with 58 lines. KOTHA produced all 15 without analysis code in the browser (0 lines) and from the command line (0 lines), with 1 and 2 initial setup steps against 3 and 4 for the two R workflows. It required more entered fields, 123 against 85 for the R script and 70 for the existing packages, mainly because it requires the estimand of every source. The comparison with the existing packages is not like for like, because they do not produce most of the outputs. The tests ran on Linux with Python 3.10 to 3.13; an earlier version was run on Windows Server 2022, the later Windows fixes were not re-tested on Windows, and Windows 11 and macOS were not tested.

## 4. Discussion

### 4.1 Principal findings

The main findings of this revision are negative. In two corrected clinical examples and a prespecified simulation, the evidence did not support the claim of the original submission that borrowing observational evidence corrects structural information loss in RCT meta-analyses. In both examples the trials contained enough information for the prespecified effect, and in neither was borrowing justified: the magnesium trials included a large trial of the high-risk patients in question, and the statin benefit required trusting confounding-prone observational estimates almost as much as randomized trials. In the simulation, fixed and full borrowing produced high false-positive rates whenever the external evidence was biased or described a different case mix, the robust MAP prior limited but did not remove this harm, and the KOTHA decision rule did not improve on robust MAP. A second prespecified simulation showed that an observable credibility check based on negative-control outcomes and reported case mix sharply reduced borrowing from invalid sources, but it also reduced borrowing from valid ones, and robust MAP gated by the same check retained more valid borrowing, so no net benefit over robust MAP was demonstrated. The check also failed its own prespecified guard for beneficial borrowing (0.490 against a threshold of 0.5), so, as specified, it risks being too conservative. When excluded patients respond differently and the external evidence is biased, aggregate data cannot identify their treatment effect, whatever method is used.

### 4.2 Information sufficiency and population relevance

The central distinction of the workflow is between the statistical information that trials contain and their relevance to the patients for whom a decision is needed. The original submission treated lower event rates in trials as evidence of insufficient information. The corrected statin example shows why this is incorrect: the trials had lower death rates than community cohorts, yet contained more than twice the events required for a hazard ratio of 0.85. Lower event rates in trials are better treated as a signal about relevance, which motivates a judgement about whether the effect differs in higher-risk patients, rather than as a reason to borrow. Conversely, an adequate total sample does not guarantee representation of a subgroup: in the design illustration, a subgroup of 10% would have had power of only 0.45. Keeping these questions separate prevents a common error in both directions.

### 4.3 What borrowing adds and when not to borrow

The Associate Editor asked what the framework adds to existing Bayesian methods. My answer is deliberately limited. The estimation in KOTHA is the robust MAP prior of Schmidli and colleagues (Schmidli et al. 2014), and the confirmatory simulation shows no gain in accuracy or error control from wrapping it in an automated decision rule. The workflow adds structure to reporting: it requires the analyst to state the target estimand, to report information sufficiency and relevance separately, to record a design-based credibility judgement that a statistical test cannot replace, to report the RCT-only result and the tipping point alongside any borrowed result, and to describe the trial that would answer the remaining question. The statin example illustrates why the credibility judgement matters: the automated rule would have borrowed, because a two-trial conflict test cannot detect a plausible bias. The Stage C simulation quantifies the trade-off involved. An observable credibility check removed most borrowing from biased or mismatched sources, but it also gave up part of the precision that valid external evidence offered, and robust MAP alone had lower RMSE in valid scenarios. Borrowing is still a positive objective: when the external evidence was unbiased and relevant, robust MAP borrowing helped in 12 of the valid Stage C scenarios and harmed in 4, all of them with large trials targeting stratum $U$, where the trials dominated the estimate and coverage stayed below 90%. Refusing to borrow from a source that is not credible and allowing borrowing from one that is are separate tasks. The Stage C check did the first well and the second poorly, and a protocol that mostly refuses would be of limited use to the patients who motivated it. The reporting structure is a property of the protocol; whether it improves decisions has not been measured. The software makes the structure usable without programming, and for one task it removed the need to write analysis code at the cost of more entered fields (Section 3.7); the time, effort and errors of analysts were not measured. Whether a design-based judgement improves decisions in practice remains to be shown, for example by applying the workflow prospectively to observational analyses that are later followed by trials enrolling the underrepresented population. I recommend not borrowing when the trials are adequate in information and relevance, when a conflict is detected, when the external design is judged not credible for the target effect, or when a benefit appears only at a tipping-point weight close to full borrowing.

The post hoc comparator analysis also qualifies the benefit of borrowing. Much of the apparent gain in power over a random-effects RCT-only analysis was matched by a common-effect analysis of the same trials, which in turn achieved this precision by ignoring heterogeneity and reporting the trial-population effect as if it were the target effect. Reported gains from borrowing therefore depend on the comparator, and studies of borrowing should report more than one.

### 4.4 Limitations

This study has several limitations. Both examples used aggregate data, which cannot adjust for case mix or estimate effects within risk strata. Only two clinical examples were analysed, both selected in the original submission, and both turned out not to support borrowing; they illustrate the workflow but do not test it. Several source values were verified only against PubMed abstracts or a published secondary dataset because full texts were not accessible; of the primary reports, only Mozaffarian and CORONA were checked against their full texts. The statin trials reported hazard ratios, while the alternative scales computable from arm counts are crude odds ratios or risk ratios; I could not construct a common-scale borrowing analysis. With two trials per example, random-effects estimates depend strongly on the heterogeneity prior. The thresholds used by the workflow (an information fraction of 1, a conflict level of 0.05 and a prior weight of 0.5) are conventional rather than validated. The simulation covered a limited factorial design, represented the credibility judgement in the confirmatory study only by an automated test and, in the Stage C study, by a model in which negative controls share a known fraction of the bias, which real negative controls may not; it did not model nonadherence or treatment switching, which change the estimand rather than add noise; and did not include commensurate, bias-adjusted or propensity-score-integrated priors (Hobbs et al. 2011; Turner et al. 2009; Wang et al. 2019). The common-effect comparator was added post hoc. Finally, the two-world example shows nonidentification only for aggregate data from trials that exclude stratum $U$; individual-level data with measured effect modifiers, or randomized recruitment from $U$, are needed to separate bias from effect modification. The example is therefore a reason to seek targeted data, not a proof that the effect in every excluded population is unidentifiable.

### 4.5 Implications and future development

For patients underrepresented in trials, the absence of a significant pooled effect should not be read as proof of no effect, but neither should observational evidence be borrowed to fill the gap without explicit judgements about relevance and credibility. When such judgements cannot be supported, the responsible conclusion is that the effect in these patients is uncertain and that a trial enrolling them, with a prespecified subgroup of adequate size, is needed. KOTHA is offered as a way of making these judgements and their consequences visible, not as a method that resolves them.

Three developments would extend the protocol. The first two have not been implemented; the third has since been released as software (Sections 2.9 and 3.7) but has not been evaluated with users. First, parameter-specific borrowing: external data may be more credible for the baseline risk or the distribution of prognostic factors in the target population than for the treatment effect, because these quantities do not require an unconfounded treatment comparison. Borrowing them would still require outcome definitions, follow-up and risk models that transport to the target population, and would need individual-level or stratified data that the aggregate examples here lack. Second, a tighter link from the evidence gap to trial design: the illustration in Section 3.6 could be extended to plan recruitment from the underrepresented stratum, with a sample size based on the event rate and effect modification assumed for that stratum and with external information credited only up to a stated bias allowance. Third, an auditable browser-based interface that asks for the target estimand and the Stage C inputs, always reports the RCT-only benchmark and the borrowing sensitivity analysis, records the provenance of every input, and never certifies causal validity automatically. Whether such an interface would reduce the burden on analysts or improve decisions would have to be measured; I make no claim that it would.

## Acknowledgments

None.

## Declaration of generative AI use

[DRAFT, AUTHOR TO CONFIRM BEFORE SUBMISSION] Devin (Cognition AI), an autonomous AI software-engineering agent [AUTHOR TO CONFIRM: version or model identifier], was used under the author's direction to write and run the analysis, simulation and software code, to retrieve and check source records and references, to draft and revise the text of the manuscript, supplementary material, response to reviewers and cover letter, to produce the figures and tables from the analysis code, and to run consistency audits. [AUTHOR TO CONFIRM: any other generative AI tools used, with name, version and purpose.] The author directed the work, [AUTHOR TO CONFIRM: reviewed and revised all AI-generated text and code and checked the terms of use of the tool,] and takes full responsibility for the integrity of the whole content, including the accuracy of the references. No AI tool is an author of this article.

## Disclosure statement

The author reports there are no competing interests to declare.

## Funding

No funding was received for this work.

## Data availability statement

The analysis code, derived datasets, simulation outputs, numerical ledger, source-verification ledger and checksums are available at https://github.com/bougtoir/kotha-rct-decomposition (directory R1, release tag r1-reproduction-v3); the script R1/run_all_R1.sh regenerates the results, figures, tables and documents. The software validation evidence summarised in Section 3.7, including all 4,477 numerical comparisons with the 13 out-of-tolerance rows, the prespecified burden protocol with its raw counts, and the platform, privacy and licence records, is in R1/evidence/software_validation, with a manifest and SHA-256 checksums. The magnesium trial data are from the metadat R package (version 1.6-0) and are listed in Supplementary Table S17. Statin values were extracted from published articles; copyrighted abstracts used for verification are not redistributed and are identified by PubMed identifiers in the ledger. Software availability: KOTHA version 0.2.0rc1 (MIT licence for the KOTHA code; bundled third-party components keep their own licences) is available as source code at https://github.com/bougtoir/kotha, as a Python package at https://pypi.org/project/kotha/ and as a web application at https://bougtoir.github.io/kotha/, and is archived at https://doi.org/10.5281/zenodo.24459449 (all versions: https://doi.org/10.5281/zenodo.24459448).


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## References

Anglemyer, Andrew, Hacsi T. Horvath, and Lisa Bero. 2014. “Healthcare outcomes assessed with observational study designs compared with those assessed in randomized trials.” *Cochrane Database of Systematic Reviews* 2014 (4): MR000034. https://doi.org/10.1002/14651858.mr000034.pub2.

Anker, Stefan D., Andrew L. Clark, Ralf Winkler, Christian Zugck, Mariantonietta Cicoira, Piotr Ponikowski, Constantinos H. Davos, et al. 2006. “Statin use and survival in patients with chronic heart failure — results from two observational studies with 5200 patients.” *International Journal of Cardiology* 112 (2): 234–242. https://doi.org/10.1016/j.ijcard.2006.03.057.

Brok, Jesper, Kristian Thorlund, Christian Gluud, and Jørn Wetterslev. 2008. “Trial sequential analysis reveals insufficient information size and potentially false positive results in many meta-analyses.” *Journal of Clinical Epidemiology* 61 (8): 763–769. https://doi.org/10.1016/j.jclinepi.2007.10.007.

Burton, Andrea, Douglas G. Altman, Patrick Royston, and Roger L. Holder. 2006. “The design of simulation studies in medical statistics.” *Statistics in Medicine* 25 (24): 4279–4292. https://doi.org/10.1002/sim.2673.

Cole, S. R., and E. A. Stuart. 2010. “Generalizing Evidence From Randomized Clinical Trials to Target Populations: The ACTG 320 Trial.” *American Journal of Epidemiology* 172 (1): 107–115. https://doi.org/10.1093/aje/kwq084.

Concato, John, Nirav Shah, and Ralph I. Horwitz. 2000. “Randomized, Controlled Trials, Observational Studies, and the Hierarchy of Research Designs.” *New England Journal of Medicine* 342 (25): 1887–1892. https://doi.org/10.1056/nejm200006223422507.

Dahabreh, Issa J., Sarah E. Robertson, Jon A. Steingrimsson, Elizabeth A. Stuart, and Miguel A. Hernán. 2020. “Extending inferences from a randomized trial to a new target population.” *Statistics in Medicine* 39 (14): 1999–2014. https://doi.org/10.1002/sim.8426.

DerSimonian, Rebecca, and Nan Laird. 1986. “Meta-analysis in clinical trials.” *Controlled Clinical Trials* 7 (3): 177–188. https://doi.org/10.1016/0197-2456(86)90046-2.

Duan, Yuyan, Keying Ye, and Eric P. Smith. 2006. “Evaluating water quality using power priors to incorporate historical information.” *Environmetrics* 17 (1): 95–106. https://doi.org/10.1002/env.752.

Efthimiou, Orestis, Dimitris Mavridis, Thomas P. A. Debray, Myrto Samara, Mark Belger, George C. M. Siontis, Stefan Leucht, Georgia Salanti, and on behalf of GetReal Work Package 4. 2017. “Combining randomized and non‐randomized evidence in network meta‐analysis.” *Statistics in Medicine* 36 (8): 1210–1226. https://doi.org/10.1002/sim.7223.

Egger, Matthias, and George Davey Smith. 1995. “Misleading meta-analysis.” *BMJ* 310 (6982): 752–754. https://doi.org/10.1136/bmj.310.6982.752.

Evans, Michael, and Hadas Moshonov. 2006. “Checking for prior-data conflict.” *Bayesian Analysis* 1 (4): 893–914. https://doi.org/10.1214/06-ba129.

Foody, JoAnne Micale, Rahman Shah, Deron Galusha, Frederick A. Masoudi, Edward P. Havranek, and Harlan M. Krumholz. 2006. “Statins and Mortality Among Elderly Patients Hospitalized With Heart Failure.” *Circulation* 113 (8): 1086–1092. https://doi.org/10.1161/circulationaha.105.591446.

GISSI-HF Investigators. 2008. “Effect of rosuvastatin in patients with chronic heart failure (the GISSI-HF trial): a randomised, double-blind, placebo-controlled trial.” *The Lancet* 372 (9645): 1231–1239. https://doi.org/10.1016/s0140-6736(08)61240-4.

Go, Alan S., Wendy Y. Lee, Jingrong Yang, Joan C. Lo, and Jerry H. Gurwitz. 2006. “Statin Therapy and Risks for Death and Hospitalization in Chronic Heart Failure.” *JAMA* 296 (17): 2105. https://doi.org/10.1001/jama.296.17.2105.

Guyatt, Gordon H., Andrew D. Oxman, Gunn E. Vist, Regina Kunz, Yngve Falck-Ytter, Pablo Alonso-Coello, and Holger J. Schünemann. 2008. “GRADE: an emerging consensus on rating quality of evidence and strength of recommendations.” *BMJ* 336 (7650): 924–926. https://doi.org/10.1136/bmj.39489.470347.ad.

Guyatt, Gordon H., Andrew D. Oxman, Regina Kunz, James Woodcock, Jan Brozek, Mark Helfand, Pablo Alonso-Coello, et al. 2011. “GRADE guidelines: 8. Rating the quality of evidence—indirectness.” *Journal of Clinical Epidemiology* 64 (12): 1303–1310. https://doi.org/10.1016/j.jclinepi.2011.04.014.

Hernán, Miguel A., and James M. Robins. 2016. “Using Big Data to Emulate a Target Trial When a Randomized Trial Is Not Available: Table 1.” *American Journal of Epidemiology* 183 (8): 758–764. https://doi.org/10.1093/aje/kwv254.

Higgins, Julian P. T., Simon G. Thompson, and David J. Spiegelhalter. 2009. “A Re-Evaluation of Random-Effects Meta-Analysis.” *Journal of the Royal Statistical Society Series A: Statistics in Society* 172 (1): 137–159. https://doi.org/10.1111/j.1467-985x.2008.00552.x.

Hobbs, Brian P., Bradley P. Carlin, Sumithra J. Mandrekar, and Daniel J. Sargent. 2011. “Hierarchical Commensurate and Power Prior Models for Adaptive Incorporation of Historical Information in Clinical Trials.” *Biometrics* 67 (3): 1047–1056. https://doi.org/10.1111/j.1541-0420.2011.01564.x.

Horwich, Tamara B., W.Robb MacLellan, and Gregg C. Fonarow. 2004. “Statin therapy is associated with improved survival in ischemic and non-ischemic heart failure.” *Journal of the American College of Cardiology* 43 (4): 642–648. https://doi.org/10.1016/j.jacc.2003.07.049.

Ibrahim, Joseph G., and Ming-Hui Chen. 2000. “Power prior distributions for regression models.” *Statistical Science* 15 (1): 46–60. https://doi.org/10.1214/ss/1009212673.

Ibrahim, Joseph G., Ming‐Hui Chen, Yeongjin Gwon, and Fang Chen. 2015. “The power prior: theory and applications.” *Statistics in Medicine* 34 (28): 3724–3749. https://doi.org/10.1002/sim.6728.

ISIS-4 Collaborative Group. 1995. “ISIS-4: A randomised factorial trial assessing early oral captopril, oral mononitrate, and intravenous magnesium sulphate in 58 050 patients with suspected acute myocardial infarction.” *The Lancet* 345 (8951): 669–685. https://doi.org/10.1016/s0140-6736(95)90865-x.

Kennedy-Martin, Tessa, Sarah Curtis, Douglas Faries, Susan Robinson, and Joseph Johnston. 2015. “A literature review on the representativeness of randomized controlled trial samples and implications for the external validity of trial results.” *Trials* 16 (1): 495. https://doi.org/10.1186/s13063-015-1023-4.

Kjekshus, John, Eduard Apetrei, Vivencio Barrios, Michael Böhm, John G.F. Cleland, Jan H. Cornel, Peter Dunselman, et al. 2007. “Rosuvastatin in Older Patients with Systolic Heart Failure.” *New England Journal of Medicine* 357 (22): 2248–2261. https://doi.org/10.1056/nejmoa0706201.

Li, Jing, Qing Zhang, Mingming Zhang, and Matthias Egger. 2007. “Intravenous magnesium for acute myocardial infarction.” *Cochrane Database of Systematic Reviews*  (2): CD002755. https://doi.org/10.1002/14651858.cd002755.pub2.

Lipsitch, Marc, Eric Tchetgen Tchetgen, and Ted Cohen. 2010. “Negative Controls.” *Epidemiology* 21 (3): 383–388. https://doi.org/10.1097/ede.0b013e3181d61eeb.

Lorgelly, Paula K., Andrew H. Briggs, Hans Wedel, Peter Dunselman, Åke Hjalmarson, John Kjekshus, Finn Waagstein, et al. 2010. “An Economic Evaluation of Rosuvastatin Treatment in Systolic Heart Failure: Evidence from the CORONA Trial.” *European Journal of Heart Failure* 12 (1): 66–74. https://doi.org/10.1093/eurjhf/hfp172.

Magnesium in Coronaries (MAGIC) Trial Investigators. 2002. “Early administration of intravenous magnesium to high-risk patients with acute myocardial infarction in the Magnesium in Coronaries (MAGIC) Trial: a randomised controlled trial.” *The Lancet* 360 (9341): 1189–1196. https://doi.org/10.1016/s0140-6736(02)11278-5.

Morris, Tim P., Ian R. White, and Michael J. Crowther. 2019. “Using simulation studies to evaluate statistical methods.” *Statistics in Medicine* 38 (11): 2074–2102. https://doi.org/10.1002/sim.8086.

Mozaffarian, Dariush, Regina Nye, and Wayne C. Levy. 2004. “Statin therapy is associated with lower mortality among patients with severe heart failure.” *The American Journal of Cardiology* 93 (9): 1124–1129. https://doi.org/10.1016/j.amjcard.2004.01.039.

Neuenschwander, Beat, Michael Branson, and David J. Spiegelhalter. 2009. “A note on the power prior.” *Statistics in Medicine* 28 (28): 3562–3566. https://doi.org/10.1002/sim.3722.

Neuenschwander, Beat, Gorana Capkun-Niggli, Michael Branson, and David J. Spiegelhalter. 2010. “Summarizing historical information on controls in clinical trials.” *Clinical Trials* 7 (1): 5–18. https://doi.org/10.1177/1740774509356002.

Onishi, Tatsuki. 2026. “KOTHA: RCT-anchored conditional borrowing workflow.” Version 0.2.0rc1. Zenodo. https://doi.org/10.5281/zenodo.24459449.

Pearl, Judea, and Elias Bareinboim. 2014. “External Validity: From Do-Calculus to Transportability Across Populations.” *Statistical Science* 29 (4): 579–595. https://doi.org/10.1214/14-sts486.

Pogue, Janice M., and Salim Yusuf. 1997. “Cumulating evidence from randomized trials: Utilizing sequential monitoring boundaries for cumulative meta-analysis.” *Controlled Clinical Trials* 18 (6): 580–593. https://doi.org/10.1016/s0197-2456(97)00051-2.

Rothwell, Peter M. 2005. “External Validity of Randomised Controlled Trials: ‘To Whom Do the Results of This Trial Apply?’” *The Lancet* 365 (9453): 82–93. https://doi.org/10.1016/s0140-6736(04)17670-8.

Röver, Christian. 2020. “Bayesian Random-Effects Meta-Analysis Using the bayesmeta R Package.” *Journal of Statistical Software* 93 (6): 1–51. https://doi.org/10.18637/jss.v093.i06.

Röver, Christian, Ralf Bender, Sofia Dias, Christopher H. Schmid, Heinz Schmidli, Sibylle Sturtz, Sebastian Weber, and Tim Friede. 2021. “On weakly informative prior distributions for the heterogeneity parameter in Bayesian random‐effects meta‐analysis.” *Research Synthesis Methods* 12 (4): 448–474. https://doi.org/10.1002/jrsm.1475.

Schmidli, Heinz, Sandro Gsteiger, Satrajit Roychoudhury, Anthony O'Hagan, David Spiegelhalter, and Beat Neuenschwander. 2014. “Robust meta‐analytic‐predictive priors in clinical trials with historical control information.” *Biometrics* 70 (4): 1023–1032. https://doi.org/10.1111/biom.12242.

Schoenfeld, David A. 1983. “Sample-Size Formula for the Proportional-Hazards Regression Model.” *Biometrics* 39 (2): 499. https://doi.org/10.2307/2531021.

Schünemann, Holger J., Carlos Cuello, Elie A. Akl, Reem A. Mustafa, Jörg J. Meerpohl, Kris Thayer, Rebecca L. Morgan, et al. 2019. “GRADE guidelines: 18. How ROBINS-I and other tools to assess risk of bias in nonrandomized studies should be used to rate the certainty of a body of evidence.” *Journal of Clinical Epidemiology* 111: 105–114. https://doi.org/10.1016/j.jclinepi.2018.01.012.

Shrank, William H., Amanda R. Patrick, and M. Alan Brookhart. 2011. “Healthy User and Related Biases in Observational Studies of Preventive Interventions: A Primer for Physicians.” *Journal of General Internal Medicine* 26 (5): 546–550. https://doi.org/10.1007/s11606-010-1609-1.

Stuart, Elizabeth A., Stephen R. Cole, Catherine P. Bradshaw, and Philip J. Leaf. 2011. “The Use of Propensity Scores to Assess the Generalizability of Results from Randomized Trials.” *Journal of the Royal Statistical Society Series A: Statistics in Society* 174 (2): 369–386. https://doi.org/10.1111/j.1467-985x.2010.00673.x.

Teo, K. K., S. Yusuf, R. Collins, P. H. Held, and R. Peto. 1991. “Effects of intravenous magnesium in suspected acute myocardial infarction: overview of randomised trials.” *BMJ* 303 (6816): 1499–1503. https://doi.org/10.1136/bmj.303.6816.1499.

Turner, Rebecca M., David J. Spiegelhalter, Gordon C. S. Smith, and Simon G. Thompson. 2009. “Bias Modelling in Evidence Synthesis.” *Journal of the Royal Statistical Society Series A: Statistics in Society* 172 (1): 21–47. https://doi.org/10.1111/j.1467-985x.2008.00547.x.

Verde, Pablo E., and Christian Ohmann. 2015. “Combining randomized and non‐randomized evidence in clinical research: a review of methods and applications.” *Research Synthesis Methods* 6 (1): 45–62. https://doi.org/10.1002/jrsm.1122.

Viechtbauer, Wolfgang. 2010. “Conducting Meta-Analyses in R with the metafor Package.” *Journal of Statistical Software* 36 (3). https://doi.org/10.18637/jss.v036.i03.

Viele, Kert, Scott Berry, Beat Neuenschwander, Billy Amzal, Fang Chen, Nathan Enas, Brian Hobbs, et al. 2014. “Use of historical control data for assessing treatment effects in clinical trials.” *Pharmaceutical Statistics* 13 (1): 41–54. https://doi.org/10.1002/pst.1589.

Wang, Chenguang, Heng Li, Wei-Chen Chen, Nelson Lu, Ram Tiwari, Yunling Xu, and Lilly Q. Yue. 2019. “Propensity score-integrated power prior approach for incorporating real-world evidence in single-arm clinical studies.” *Journal of Biopharmaceutical Statistics* 29 (5): 731–748. https://doi.org/10.1080/10543406.2019.1657133.

Weber, Sebastian, Yue Li, John W., III Seaman, Tomoyuki Kakizume, and Heinz Schmidli. 2021. “Applying Meta-Analytic-Predictive Priors with the R Bayesian Evidence Synthesis Tools.” *Journal of Statistical Software* 100 (19): 1–32. https://doi.org/10.18637/jss.v100.i19.

Wetterslev, Jørn, Kristian Thorlund, Jesper Brok, and Christian Gluud. 2009. “Estimating required information size by quantifying diversity in random-effects model meta-analyses.” *BMC Medical Research Methodology* 9 (1): 86. https://doi.org/10.1186/1471-2288-9-86.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## Tables

Table 1. Evidence used in the two clinical examples.

(A) Statins in chronic heart failure (all-cause death; hazard ratios as published)

| Study | Design | Population | Follow-up | N | Deaths | Estimate (95% CI) | Use |
|---|---|---|---|---|---|---|---|
| CORONA 2007 | RCT | age>=60 NYHA II-IV ischaemic systolic HF | median 32.8 months | 5,011 | 1,487 | HR 0.95 (0.86 to 1.05) | primary |
| GISSI-HF 2008 | RCT | age>=18 chronic HF NYHA II-IV any cause | median 3.9 years | 4,574 | 1,301 | HR 1.00 (0.90 to 1.12) [95.5% CI] | primary |
| Mozaffarian 2004 | Cohort | EF<30% NYHA IIIB-IV severe HF | mean 1.3 years | 1,153 | 413 | HR 0.52 (0.30 to 0.89) | primary |
| Go 2006 | Cohort | adults with chronic HF no prior statin | median 2.4 years | 24,598 | 8,235 | HR 0.76 (0.72 to 0.80) | primary |
| Foody 2006 | Cohort | age>=65 hospitalised HF no contraindication | 3 years | 54,960 | NR | HR 0.82 (0.79 to 0.85) | primary |
| Anker 2006 (ELITE 2) | Cohort | CHF trial participants | not stated in abstract | 3,132 | NR | HR 0.66 (0.47 to 0.93) | primary |
| Anker 2006 (5 centres) | Cohort | CHF referral patients | not stated in abstract | 2,068 | NR | HR 0.58 (0.44 to 0.77) | primary |
| Horwich 2004 | Cohort | systolic HF EF<=40% transplant referral | 1-year survival reported | 551 | NR | HR 0.41 (0.18 to 0.94) | sensitivity only |

(B) Intravenous magnesium in suspected acute myocardial infarction (all-cause mortality; Li et al. 2007 dataset)

| Evidence set | Trials | Deaths | Common-effect OR (95% CI) | Random-effects OR (95% CI) | I² (%) |
|---|---|---|---|---|---|
| Li2007 all 22 (primary) | 22 | 5,894 | 0.99 (0.94-1.05) | 0.66 (0.53-0.82) | 64 |
| Li2007 without MAGIC | 21 | 4,947 | 0.99 (0.94-1.05) | 0.54 (0.40-0.74) | 65 |
| Small trials only (<5000) | 20 | 628 | 0.60 (0.51-0.72) | 0.57 (0.46-0.70) | 8 |
| Large trials only (ISIS-4, MAGIC) | 2 | 5,266 | 1.05 (0.99-1.11) | 1.05 (0.99-1.11) | 0 |
| Pre-ISIS-4 (published <1995) | 11 | 312 | 0.65 (0.51-0.83) | 0.60 (0.44-0.82) | 7 |

Abbreviations: CI, confidence interval; HR, hazard ratio; OR, odds ratio; RCT, randomized controlled trial. Values verified against PubMed abstracts or the published dataset; see Supplementary Table S1 for verification status.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Table 2. RCT-only and borrowing analyses in the two clinical examples. RCT-only is the primary analysis in both examples; all borrowing analyses are sensitivity analyses.

| Example | Analysis | Random-effects RCT model: estimate (95% CrI) | Random-effects RCT model: P(benefit) | Common-effect RCT model: estimate (95% CrI) | Common-effect RCT model: P(benefit) |
|---|---|---|---|---|---|
| Statins (HR) | RCT-only | 0.97 (0.62 to 1.54) | 0.62 | 0.97 (0.90 to 1.05) | 0.77 |
| Statins (HR) | Fixed power prior, α = 0.3 | 0.93 (0.62 to 1.09) | 0.84 | 0.96 (0.90 to 1.04) | 0.84 |
| Statins (HR) | Full borrowing, α = 1 | 0.81 (0.62 to 0.99) | 0.98 | 0.95 (0.88 to 1.02) | 0.94 |
| Statins (HR) | Normalized power prior | 0.90 (0.62 to 1.10) | 0.87 | 0.96 (0.89 to 1.04) | 0.85 |
| Statins (HR) | Robust MAP, w = 0.5 | 0.94 (0.62 to 1.19) | 0.77 | 0.97 (0.90 to 1.04) | 0.81 |
| Statins (HR) | Robust MAP, w = 0.2 | 0.94 (0.62 to 1.14) | 0.79 | 0.97 (0.90 to 1.04) | 0.82 |
| Statins (HR) | Robust MAP, w = 0.8 | 0.96 (0.62 to 1.32) | 0.71 | 0.97 (0.90 to 1.04) | 0.80 |
| Magnesium (OR) | RCT-only | 1.04 (0.65 to 1.63) | 0.32 | 1.05 (0.99 to 1.11) | 0.05 |
| Magnesium (OR) | Fixed power prior, α = 0.3 | 0.92 (0.46 to 1.14) | 0.68 | 1.04 (0.99 to 1.10) | 0.07 |
| Magnesium (OR) | Full borrowing, α = 1 | 0.60 (0.42 to 0.88) | 1.00 | 1.03 (0.97 to 1.09) | 0.16 |
| Magnesium (OR) | Normalized power prior | 0.91 (0.45 to 1.21) | 0.65 | 1.05 (0.99 to 1.11) | 0.06 |
| Magnesium (OR) | Robust MAP, w = 0.5 | 1.01 (0.52 to 1.37) | 0.47 | 1.05 (0.99 to 1.11) | 0.05 |
| Magnesium (OR) | Robust MAP, w = 0.2 | 0.99 (0.50 to 1.25) | 0.54 | 1.05 (0.99 to 1.11) | 0.06 |
| Magnesium (OR) | Robust MAP, w = 0.8 | 1.03 (0.57 to 1.49) | 0.39 | 1.05 (0.99 to 1.11) | 0.05 |

Estimates are posterior medians. P(benefit) is the posterior probability that the ratio is below 1. For magnesium, the RCT evidence is ISIS-4 and MAGIC and the external evidence is the 20 smaller trials. Abbreviations: CrI, credible interval; HR, hazard ratio; MAP, meta-analytic-predictive; OR, odds ratio; RCT, randomized controlled trial; w, prior weight of the vague component.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Table 3. Operating characteristics of the compared methods in the prespecified simulation (1,000 replications per scenario).

(A) Main factorial: 48 scenarios; estimand, target-population effect

| Method | Maximum type I error | Mean power (valid, non-null) | Minimum coverage | Median RMSE | Maximum |bias| | Helps / harms / unclear |
|---|---|---|---|---|---|---|
| RCT-only (random effects) | 0.004 | 0.275 | 0.917 | 0.117 | 0.104 | reference |
| RCT-only (common effect; post hoc) | 0.053 | 0.622 | 0.421 | 0.117 | 0.105 | — |
| Fixed power prior, α = 0.3 | 0.851 | 0.848 | 0.134 | 0.084 | 0.300 | 24 / 21 / 3 |
| Always borrow, α = 1 | 1.000 | 0.990 | 0.000 | 0.098 | 0.363 | 12 / 36 / 0 |
| Normalized power prior | 0.427 | 0.861 | 0.573 | 0.081 | 0.270 | 28 / 18 / 2 |
| Robust MAP, w = 0.5 | 0.107 | 0.648 | 0.893 | 0.081 | 0.122 | 38 / 8 / 2 |
| KOTHA workflow (primary) | 0.107 | 0.648 | 0.888 | 0.087 | 0.111 | 29 / 10 / 9 |
| KOTHA workflow (mean-based test) | 0.107 | 0.647 | 0.888 | 0.097 | 0.101 | 24 / 11 / 13 |
| Observational data only | 1.000 | 0.978 | 0.000 | 0.126 | 0.392 | — |

(B) Underrepresented stratum: 18 scenarios; estimand, effect in the stratum

| Method | Maximum type I error | Mean power (valid, non-null) | Minimum coverage | Median RMSE | Maximum |bias| | Helps / harms / unclear |
|---|---|---|---|---|---|---|
| RCT-only (random effects) | 0.002 | 0.478 | 0.004 | 0.054 | 0.403 | reference |
| RCT-only (common effect; post hoc) | 0.051 | 0.752 | 0.000 | 0.054 | 0.404 | — |
| Fixed power prior, α = 0.3 | 0.289 | 0.916 | 0.711 | 0.115 | 0.172 | 7 / 8 / 3 |
| Always borrow, α = 1 | 0.914 | 0.999 | 0.086 | 0.073 | 0.220 | 6 / 12 / 0 |
| Normalized power prior | 0.113 | 0.773 | 0.867 | 0.110 | 0.233 | 8 / 8 / 2 |
| Robust MAP, w = 0.5 | 0.032 | 0.686 | 0.362 | 0.073 | 0.378 | 6 / 10 / 2 |
| KOTHA workflow (primary) | 0.032 | 0.624 | 0.007 | 0.062 | 0.400 | 3 / 10 / 5 |
| KOTHA workflow (mean-based test) | 0.029 | 0.608 | 0.004 | 0.060 | 0.403 | 2 / 10 / 6 |
| Observational data only | 0.990 | 0.982 | 0.006 | 0.107 | 0.252 | — |

Verdicts use the prespecified rules with random-effects RCT-only as reference (Supplementary Table S9 repeats them against the post hoc common-effect comparator). Maximum Monte Carlo standard errors: type I error 0.010, coverage 0.016. Abbreviations: MAP, meta-analytic-predictive; RMSE, root mean squared error.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

Table 4. Targeted validation of Stage C (72 scenarios, 1,000 replications each).

| Method | Borrowing when valid | Borrowing when invalid | Maximum type I error | Mean RMSE, valid, small trials | Helps / harms, valid | Helps / harms, invalid |
|---|---|---|---|---|---|---|
| Fixed power prior, α = 0.3 | 1.000 | 1.000 | 0.918 | 0.072 | 12 / 4 | 20 / 36 |
| Robust MAP alone, w = 0.5 | 1.000 | 1.000 | 0.033 | 0.156 | 12 / 4 | 44 / 8 |
| KOTHA rule without Stage C | 0.764 | 0.564 | 0.033 | 0.177 | 9 / 7 | 26 / 20 |
| KOTHA rule with Stage C | 0.488 | 0.039 | 0.001 | 0.221 | 8 / 8 | 4 / 16 |
| KOTHA rule, negative-control condition only | 0.488 | 0.154 | 0.010 | 0.221 | 8 / 8 | 12 / 16 |
| Robust MAP gated by Stage C only | 0.628 | 0.057 | 0.001 | 0.211 | 12 / 4 | 4 / 16 |

Borrowing frequencies are proportions of replications. Robust MAP alone combines the external evidence in every replication by construction and discounts it adaptively. Mean RMSE of RCT-only in the valid scenarios with 200 patients per trial arm: 0.280. Verdicts use the prespecified rules with random-effects RCT-only as reference; 16 scenarios were valid and 56 invalid. Type I error was evaluable only in the matched and mismatched configurations with a null effect. Abbreviations: MAP, meta-analytic-predictive; RMSE, root mean squared error.


```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## Figure captions

Figure 1. The KOTHA workflow. Stages A to F separate the target estimand, information sufficiency and population relevance, external evidence credibility, the borrowing decision, sensitivity analysis, and interpretation with future research needs. When borrowing is chosen, estimation uses an existing robust meta-analytic-predictive prior.

Figure 2. Information sufficiency for the prespecified clinically relevant effect. (A) Statins: power of a trial set of the existing size as a function of the true hazard ratio at three baseline mortality rates. (B) Magnesium: power as a function of the true odds ratio by control risk and trial size. Dashed horizontal line, 80% power; dotted vertical line, prespecified effect of 0.85.

Figure 3. Study estimates and borrowing analyses. (A) Statins in heart failure, hazard ratios. (B) Intravenous magnesium in acute myocardial infarction, odds ratios; the external evidence is the pooled result of the small trials. Squares, study or external estimates with 95% confidence or credible intervals; diamonds, random-effects syntheses; circles, common-effect syntheses.

Figure 4. Operating characteristics in the 48 main simulation scenarios. (A) Type I error in the null scenarios; dashed line, 0.05. (B) Root mean squared error for the target-population effect. (C) Coverage of 95% intervals; dashed line, 0.95. Circles, scenarios in which borrowing was valid; crosses, scenarios in which it was not. The common-effect RCT-only comparator (CE) is a post hoc sensitivity analysis fitted to the same datasets.

Figure 5. Bias for the effect in the underrepresented stratum in the 18 underrepresented-stratum scenarios. (A) Stratum represented in the trials but sparse. (B) Stratum excluded from the trials, same effect. (C) Stratum excluded, different effect. Symbols indicate observational bias of 0, −0.10 and −0.25 on the log odds ratio scale.

Figure 6. Targeted validation of Stage C (72 scenarios, 1,000 replications each). (A) Proportion of replications in which external evidence was borrowed, by population configuration and observational bias, for the KOTHA rule without and with Stage C and for robust MAP gated by Stage C alone; robust MAP alone combines the external evidence in every replication and is not shown. Matched and stratum-U configurations are valid only when the bias is 0; the mismatched configuration is never valid. (B) Mean RMSE in the valid scenarios by configuration and trial size, averaged over the true effect and the negative-control bias share.
