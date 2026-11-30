# KOTHA S1 — Competitor evidence ledger

Raw snapshots: `R1/data/raw/software_s1/` (64 files, SHA-256 in `ACQUISITION_LEDGER_S1.csv`). Retrieved 2026-11-22 (UTC). Status codes in the feature matrix: PRESENT/PARTIAL/ABSENT are based only on the evidence listed; anything not inspected is UNVERIFIED. ABSENT means "not in the inspected function index or API arguments", not "impossible by user scripting".

| ID | Evidence | What it supports | Verification level |
|---|---|---|---|
| E01 | `crandb/RBesT.json` | Version 1.12-0, GPL (>=3), CRAN 2026-09-18 | Metadata |
| E02 | `docs/rbest_ref.html` (63 functions: gMAP, robustify, postmix, ess, oc1S/oc2S, pos1S/pos2S, decision1S/2S, write_mix_json, forest_plot) | Robust MAP, OC/design, ESS, JSON export of mixtures; no power-prior or tipping-point function in index | Function index |
| E03 | `software_s1/benchmark/r_api_formals.txt` | gMAP/robustify/postmix arguments contain no estimand, population, outcome or provenance fields | API arguments |
| E04 | `crandb/psborrow2.json`; `readme/Genentech_psborrow2.md` | v0.0.5.1, Apache-2.0; hierarchical commensurate prior | Metadata + README |
| E05 | `docs/psborrow2_ref.html` | borrowing_none, borrowing_full, borrowing_fixed_power_prior, borrowing_hierarchical_commensurate; simulation objects; CmdStan checks. No robust MAP in index | Function index; not run (needs CmdStan) |
| E06 | `crandb/BayesPPD.json` (Description) | Power prior and normalized power prior for GLMs; power/type I error design; R Journal 2023 | Metadata |
| E07 | `crandb/bayesmeta.json`; formals in `r_api_formals.txt` | Random-effects MA with user priors for mu and tau; no estimand fields | Metadata + API |
| E08 | `docs/bayesmeta_readme.html` | GitLab returned an HTML shell, not the README; web-interface claim not verified | Failed retrieval |
| E09 | `crandb/hdbayes.json`; `readme/ethan-alt_hdbayes.md` | BHM, commensurate, robust MAP, power prior, NPP for GLMs (README headings) | README |
| E10 | `crandb/historicalborrow.json`; `docs/hb_ref.html` | independent/pool/hierarchical/mixture models, ESS, simulation | Function index |
| E11 | `crandb/bayesDP.json`; `docs/bayesdp_ref.html` | Discount prior with data-driven discount (alpha_discount) | Function index |
| E12 | `crandb/SAMprior.json` | Self-adapting mixture prior and OC | Metadata |
| E13 | `crandb/beastt.json`; `docs/beastt_ref.html` | Power priors, robustify_norm/mvnorm, propensity-score weighting tools, simulation | Function index |
| E14 | `crandb/NPP.json` | Normalized power prior sampling | Metadata |
| E15 | `crandb/psrwe.json` | PS-integrated power prior / composite likelihood for RWE | Metadata |
| E16 | `readme/ndohpenngit_ClinicalBayes.md` | Shiny app: rMAP and power prior (binary), target-ESS alpha calibration, commensurate prior via CmdStanR, OC simulation, posterior decision | README (self-description) |
| E17 | `docs/clinicalbayes_live.html` | Live shinyapps.io page responded (server-side R) | HTTP fetch only; UI not exercised |
| E18 | `github/search_RBesT_shiny.json`; `readme/AStemke_mapprior.md` (14 bytes) | Stale 2020 RBesT Shiny repo with no usable README | Search hit only |
| E19 | HTTP checks | rshiny.gwdg.de bayesmeta app: no response; jasp-stats.org: HTTP 202 with no content | Not reachable |
| E20 | `R1/code/kotha_borrow.py`, `R1/tests/test_kotha_borrow.py` (6 tests pass) | KOTHA engine methods | Code + tests |
| E21 | `software_s1/benchmark/result_r_crosscheck.json` | Independent agreement: bayesmeta RCT-only posterior ≤3.4e-4 and external summary ≤3.8e-5 (log scale); RBesT postmix (tau = 0) robust MAP ≤3.5e-5, mixture weight ≤2.2e-16 | Executed (R 4.6.2, bayesmeta 3.5, RBesT 1.12.0) |
| E22 | `software_s1/benchmark/result_pyodide.json`, `result_browser_chrome.json` | Unmodified engine in Pyodide (Node 20.18.1; Chrome 156 desktop): max abs diff 3.3e-16 vs CPython | Executed |

Searches that returned nothing: GitHub repository search for "robust MAP prior shiny", "dynamic borrowing shiny", "historical borrowing shiny", "external control borrowing shiny" (0 hits each). Absence of search hits is not evidence that no such tool exists. General web search was not available from the VM (DuckDuckGo HTML returned no parsable results), so commercial or non-GitHub tools (e.g., vendor platforms such as East/Solara or FACTS) were not audited: UNVERIFIED.

## Competitor narrative
Borrowing computations are well served. RBesT (robust MAP, OC, ESS), psborrow2 (power prior, commensurate prior, simulation), hdbayes (MAP, commensurate, power and normalized power priors for GLMs), BayesPPD, NPP, SAMprior, bayesDP, historicalborrow, beastt and psrwe cover every borrowing estimator KOTHA uses and several it does not. ClinicalBayes already offers browser access (server-side Shiny) to rMAP, power priors with ESS calibration, commensurate priors and OC simulation. KOTHA has no claim to computational novelty or to being the first browser tool for borrowing.

In the inspected interfaces, no product exposed structured fields for the target estimand, source-level provenance, a recorded human design-credibility decision kept separate from the statistical test, a mandatory RCT-only-first display, a tipping-point report and a non-identifiability warning together. This combination appears underprovided; that is a statement about the inspected evidence, not a proven gap.
