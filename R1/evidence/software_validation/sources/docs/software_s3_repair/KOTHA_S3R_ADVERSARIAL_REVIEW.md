# KOTHA S3-R — Five adversarial reviews

Written by the validator (Devin) taking each role in turn after the repair and Linux rerun. These are structured self-critiques, not external peer review. Each review lists its strongest objection, what the evidence shows, and the residual verdict.

## 1. AE-1 skeptic ("what does this add over robust MAP?")
- **Objection.** Every computation is available in RBesT/bayesmeta/ClinicalBayes (`KOTHA_S3R_COMPETITOR_FUNCTION_CHECK.md`). The prespecified Stage C criterion for beneficial borrowing failed (0.4895 < 0.5). A workflow that reports more but decides no better is not a contribution to decision-making.
- **Evidence.** Agreed on both facts. The software adds record-keeping (per-source estimand and provenance, a separately recorded human Stage C judgement, RCT-only-first output, recompute-on-import). The burden benchmark shows no code is needed for this task, but *more* user-entered fields (123 vs 85) and no reduction in human scientific decisions.
- **Verdict.** AE-1 remains **unresolved**. No net scientific or decision benefit is shown. Eligible claim: a reproducible reporting workflow with a stated scope; ineligible: better decisions, superiority over robust MAP.

## 2. Statistician
- **Objections.** (i) 401-point τ grid on [0, 2] truncates τ; (ii) NPP uses a discrete α grid labelled U(0,1); (iii) power priors ignore between-study τ² of the external set while robust MAP uses V_E + E[τ_E²], so methods are not like-for-like; (iv) normal approximation on the log scale from published CIs; (v) robust MAP vague component N(m_E, 2²) is a convention.
- **Evidence.** REF-H401 agreement ≤ 1e-8 isolates grid error from algorithm error; continuous-τ REF-H differences are reported against 1e-3 without widening. (ii)–(v) are documented R1 engine definitions (semantic audit items 5–8); the NPP label is MINOR and frozen with the R1 numbers. Original bayesmeta (2) and RBesT (9) FAIL rows are retained.
- **Verdict.** Acceptable for a frozen, documented engine; the label and like-for-like caveats must stay in the documentation. Not a novel estimator.

## 3. Clinical trialist
- **Objections.** Observational statin HRs are as-treated and confounded; borrowing them toward an ITT target is dangerous; a "credible" button could be clicked without justification.
- **Evidence.** RCT-only is always primary; Stage C requires reasons, assessor and date; the software does not judge credibility and says so; estimand mismatches are flagged. The verification layer cannot tell whether the Stage C judgement in a file is the original assessor's (F10-type edit is detected only with a trusted original job).
- **Verdict.** Safeguards are procedural, not inferential. The tool cannot prevent misuse by a user who enters "credible" without grounds. Transportability and causal validity are outside its scope.

## 4. Software maintainer
- **Objections.** Unkeyed SHA-256 was presented as verification (S3 blocker); single-developer project; Pyodide pinned to 0.26.4; sdist not byte-reproducible; dependence on CDN fallbacks.
- **Evidence.** S3-R replaced hash-only checks by recomputation with exact/1e-10 comparison and three separated states; F0–F9 rejected on Python 3.10–3.13 wheel and sdist and in the browsers; 57 tests. Wheel and Web manifest byte-reproducible with `SOURCE_DATE_EPOCH`; sdist differs only in archive metadata. Pyodide is self-hosted; the worker sets a local `indexURL` and the CSP blocks other origins; a CDN string remains inside `pyodide.js` as dead fallback text.
- **Verdict.** Linux repair is adequate. Residual: no signing/authentication of results; no long-term maintenance commitment; tested in a Linux environment only; native Windows 11 validation PENDING.

## 5. Privacy reviewer
- **Objections.** A browser app might upload data; local storage might retain analyses; third-party code might phone home.
- **Evidence.** In every Linux browser run, requests went only to the serving origin, GET only, no POST bytes, no query strings; no storage written; CSP `connect-src 'self'`. Only published aggregate estimates are accepted; patient-level data are not supported.
- **Verdict.** Acceptable for aggregate data on Linux browsers tested. Not assessed: browser extensions, enterprise proxies, browsers on operating systems other than Linux, hosted deployment (not deployed).

## Cross-cutting conclusion
The repair removes the S3 blocking defect. None of the reviews changes the scientific conclusion: KOTHA is a decision/reporting workflow, not a new estimator; it is not shown to outperform robust MAP or to improve decisions.
