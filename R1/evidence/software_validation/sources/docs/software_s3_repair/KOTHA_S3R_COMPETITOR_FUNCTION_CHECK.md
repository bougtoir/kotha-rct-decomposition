# KOTHA S3-R — Competitor function check (functions and UI exercised, not READMEs)

Date 2026-11-22, Linux VM, R 4.6.2. Script: `R1/kotha_pkg/tools/s3r_competitor/exercise_competitors.R` (statin aggregates: 2 RCT, 5 observational log-HRs) and `probe_clinicalbayes.py` (public Shiny app opened in Chrome, tabs and input labels recorded, screenshots). Raw: `evidence/competitor/`. CRAN binaries for BayesPPD, historicalborrow, bayesDP, SAMprior, NPP, psrwe were installed from r2u for this check (`install.log`; this also upgraded system `survival` 3.8-12 and `MASS` 7.3-66; RBesT 1.12.0 and bayesmeta 3.5 unchanged). psborrow2 and hdbayes (Stan/CmdStan) were not installed: function-level status UNVERIFIED.

| Product | What was executed | Observed | Implication for KOTHA claims |
|---|---|---|---|
| RBesT 1.12.0 | `gMAP` (HalfNormal(0.5) τ, N(0,10²)), `automixfit`, `robustify(w=0.5)`, `postmix` with pooled RCT log-HR | MAP predictive mean −0.347, SD 0.262; P(HR<1) 0.820; posterior informative weight 0.639 (gMAP divergence warning) | Robust MAP with aggregate log-effects works natively. KOTHA's robust MAP is not new |
| bayesmeta 3.5 | RCT-only RE, HalfNormal(0.5) τ, N(0,10²) μ | mean −0.026, P(HR<1) 0.625 | RCT-only Bayesian RE available natively |
| metafor 5.2.1 | `rma` REML + prediction interval on external log-HRs | μ −0.325, PI −0.596 to −0.053 | Frequentist pooling/PI available |
| bayesDP 1.3.8 | `bdpnormal` one-arm with summary mean/SD/N (log-HR mapped by this audit to a normal mean with σ/√N = SE) | Weibull discount α = 0.000 (external fully discounted), posterior mean −0.028 | Adaptive discounting with summary inputs exists; the HR mapping is our adaptation |
| SAMprior 3.0.0 | `SAM_weight(LRT, δ = 0.2)` with the RBesT MAP | w = 3.1e-14 | Conflict-adaptive mixture weighting exists |
| NPP 0.7.0 | signature only (`NormalNPP_MCMC`) | needs per-arm n, mean, variance | normalised power prior exists; not run on HR aggregates |
| BayesPPD 1.1.3 | signature only (`glm.fixed.a0`) | patient-level `y`, `x` | patient-level; not comparable on aggregates |
| historicalborrow 1.1.1 | signature only (`hb_mcmc_mixture`) | patient-level data frame | patient-level |
| psrwe 3.2.2 | exports | propensity-score RWE; needs covariates | patient-level |
| ClinicalBayes (npenn.shinyapps.io) | UI opened; 9 tabs exercised | binary (events/N) and continuous (mean/SD/N) endpoints; rMAP, power prior with target-ESS α calibration, commensurate (Stan), decision P(Δ>Δ*), OC simulation, HTML/PDF report, CSV upload/download | browser access, rMAP/power prior, OC and report already exist online. No hazard-ratio/log-effect aggregate input, no estimand, provenance or design-credibility fields were found on the pages visited (text search; absence on unvisited sub-panels not excluded) |
| psborrow2, hdbayes | not installed | — | UNVERIFIED at function level |

Name search of exports (`estimand`, `provenance`, `tipping`, `report`, `export|json|save`, `conflict|compat|prior_data`) is in the CSV; it is a weak check because features may exist under other names.

**Conclusion.** Every statistical component KOTHA uses is available in existing software, and ClinicalBayes already offers browser-based rMAP/power-prior analysis with reports. What was not found in the functions and pages exercised is the combination of structured per-source estimand/provenance fields, a separately recorded human design-credibility judgement, RCT-only-first output, and recompute-on-import verification of exported results. This is a workflow/reporting difference, not a methodological one, and it is not shown to improve decisions (AE-1; Stage C 0.4895 < 0.5).
