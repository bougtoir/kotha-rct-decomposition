# Gate 3H — Incremental value and competitor audit

## Existing methods covering KOTHA components
| KOTHA stage | Existing method (cited in MS) | Existing software (verified on CRAN 2026-11-22) |
|---|---|---|
| Information sufficiency | Required information size, TSA (Pogue 1997; Brok 2008; Wetterslev 2009) | — |
| Population relevance | Generalizability/transportability (Cole 2010; Stuart 2011; Pearl 2014; Dahabreh 2020); GRADE indirectness | — |
| Statistical conflict | Prior-data conflict (Evans 2006); robust mixture (Schmidli 2014) | RBesT "R Bayesian Evidence Synthesis Tools" (Weber 2021, JSS 100(19); added to MS as weber2021) |
| Borrowing | Power priors (Ibrahim 2000, 2015), commensurate (Hobbs 2011), robust MAP (Neuenschwander 2010; Schmidli 2014) | RBesT; psborrow2 "Bayesian Dynamic Borrowing Analysis and Simulation"; BayesPPD "Bayesian Power Prior Design"; bayesmeta |
| Bias modelling | Turner 2009; Verde 2015; Efthimiou 2017 | — |
| Credibility (negative controls) | Lipsitch 2010 | — |

The CRAN package names/titles were checked by HTTP only; their features were not audited in depth. Only RBesT is cited in the manuscript (DOI verified via Crossref, persisted `data/raw/crossref/weber2021.json`).

## What KOTHA adds
A fixed order and mandatory reporting of four judgements (information, relevance, credibility for the target estimand, borrowing amount) plus the RCT-only benchmark, tipping point and the trial needed. This is a reporting/decision protocol. It is "robust MAP plus a structured checklist"; the revised text says this directly (MS 1 ¶4, 4.3; response AE-1).

## What KOTHA does not add (evidence)
- No estimator gain (core simulation; KOTHA uses robust MAP).
- No net decision gain over robust MAP + the same screen (Stage C).
- Prespecified beneficial-borrowing guard failed.

## AE-1 classification
Unchanged: NOT SUPPORTED as resolved. Gate 3H changes only how the answer is communicated.
