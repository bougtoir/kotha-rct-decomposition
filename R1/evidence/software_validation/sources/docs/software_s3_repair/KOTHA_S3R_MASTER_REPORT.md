# KOTHA Software Gate S3-R — Linux repair and Linux S3 rerun (master report)

Date: 2026-11-22. Branch `devin/1795331592-kotha-software-s3`, [PR #857](https://github.com/bougtoir/wip/pull/857) (stacked on [PR #856](https://github.com/bougtoir/wip/pull/856)). Final tested code commit: `2979b06268dfd0feef99032c6ece7228e61c7edf` (later commits add documents, evidence and report generators only; package sources last changed in `05fdc3571`, before the package matrix ran). Validator: Devin (the same agent family as the implementer; this is not external peer review).

All testing in this report was done in a Linux environment (Ubuntu VM). Browser rows for Edge, Firefox, WebKit and the two phone profiles are those engines running on Linux; phone rows are Playwright device emulation. None of it is Windows native validation.

## 1. Gate summary

| Item | Result |
|---|---|
| Linux repair | **PASS** — rehashed forged results are no longer shown as verified (D1); 15 further defects fixed or recorded (D2–D16) (`KOTHA_S3R_DEFECT_FIX_LEDGER.md`) |
| Linux S3 rerun | **PASS WITH EXPLICIT LIMITATIONS** — see §3; original reference FAIL rows kept |
| Windows native validation | **PENDING** (`WINDOWS VALIDATION PENDING`; runbook `KOTHA_S3R_WINDOWS_RUNBOOK.md`). Not started: the per-ACU price needed to check the author's ≈ USD 10 limit was not available |
| Engine SHA-256 and 869-item ledger | **UNCHANGED** — engine `7b7d07f4bf6e29833ea869e82db5141258a8408682aa2f3ddd1e6059a8a2e7ef`; `results/numerical_ledger_R1.json` `291aca4a0d47deeaa82304d80fa8e13103315097b8aac958cb1de12a50edcdf0` (869 entries) in the working tree and every fresh clone (`evidence/ledger_engine_compare.txt`) |
| Result integrity | **RECOMPUTED MATCH** for genuine files (G1, G2); **NOT VERIFIED** for F0–F9; F10 (Stage C edited in the embedded job and honestly re-run) is **RECOMPUTED MATCH, original job NOT CHECKED** unless the original job is supplied, in which case **NOT VERIFIED**. Recomputation agreement is not evidence of the original job's authenticity, authorship or provenance |
| Prespecified burden endpoints | met for one task / one validator as engineering counts (§5); no human-participant claim |
| Reference comparisons | original S3 FAILs kept (bayesmeta 2, RBesT 9); S3-R adds REF-Hquad FAIL 2 (N5) explained by the engine's τ truncation at 2 (§4) |
| Privacy | same-origin GET only, 0 POST bytes, no storage in the Linux browsers tested; IndexedDB, extensions, proxies and deployed copies UNTESTED |
| AE-1 | **UNRESOLVED** — Stage C criterion not met (0.4895 < 0.5); no net decision benefit shown; KOTHA is not shown to outperform robust MAP |
| S4 readiness | **READY WITH EXPLICIT LIMITATIONS** (§8) |
| merge / public sync / deploy / upload / submission | **NOT DONE** |

## 2. What was repaired (details and commits in the defect ledger)

- **D1 (blocker).** `verify_by_recomputation` (`kotha_pkg/src/kotha/verify.py`) reports three states separately: (a) integrity, (b) current-engine recomputation of the embedded job compared leaf by leaf (numbers 1e-10 absolute; all other fields exact except `created_at`, `result_hash`, `software.runtime`, `software.build`; key sets, array lengths, types, NaN/Inf), (c) comparison with an independently supplied original job. `verified` is true only if (a) and (b) pass and (c) is not a mismatch. Skipped, failed, timed-out or cancelled recomputation is never shown as verified. CLI exit 3; `kotha report` refuses; the Web app recomputes in its worker with progress, Cancel and a 120 s timeout before anything is rendered.
- **D2.** Without a supplied original job, CLI and Web state that the inputs, including Stage C, come from the file and could have been edited; every summary says verification does not prove authorship, provenance, causal validity, transportability or the original Stage C judgement.
- **D3–D6.** `stage_c: null` ≡ omitted in one place (`contract.NULL_MEANS_ABSENT`, legacy S2 digests still accepted); duplicate labels rejected (`E_LABEL_DUPLICATE`); missing/malformed input → one-line `kotha: error:` and exit 2; build/test dependencies declared.
- **D13–D14 (found in the rerun).** Report-preview stylesheet was blocked by CSP in all Linux browsers; the preview is now a same-origin static frame (`report_frame.html`, CSP `default-src 'none'; style-src 'self'`, sandbox without scripts) filled from an inertly parsed copy of the report. Reflow at 320 CSS px fixed for form grids, file inputs and long hash lines.
- **D15–D16 (information).** The N5 REF-Hquad gap comes from the engine's τ truncation at 2, not from the grid (§4); WebKit CSP messages seen in clean5 were raised by the test driver's own screenshots and are now recorded apart from application errors.

## 3. Linux S3 rerun

Package (fresh venvs, Python 3.10/3.11/3.12/3.13 × wheel/sdist = 8 installs): install, 57 tests, `kotha run/verify/report` all exit 0; F0–F9 exit 3; F10 exit 0 without `--job`; G1/G2 exit 0; missing file / malformed JSON exit 2 with no traceback (`evidence/pkgmatrix/`).

Web app (fresh clone of `2979b0626`, `webapp/build.py --fetch-runtime`, all runtime files checked against the SHA-256 ledger): in Chrome 156, Edge 158, Firefox 159 and WebKit 27.2 on Linux, and in Pixel 7 (Chromium) and iPhone 13 (WebKit) device emulation on Linux: runtime ready in 5.6–8.9 s with engine self-check diff 0; 11/11 cases run and downloaded; F0–F9 imports rejected, G1/G2/F10 shown (F10 with original job not checked); report preview filled and `report.css` applied in 11/11 cases; 0 application console/CSP errors (WebKit: 19 further CSP messages per run came from Playwright's own screenshot style injection and are recorded separately, D16); requests only GET to 127.0.0.1:8791, 0 POST bytes, no page query strings; localStorage, sessionStorage, cookies and Cache Storage empty after the run (`evidence/platform_rerun6/`, `KOTHA_S3R_PLATFORM_MATRIX.csv`). Edge additionally logged its own `edge://` download-UI URLs, which are browser chrome, not page requests.

Numerical: web vs CPython for all 11 cases ≤ 2.4e-14; web vs the R1 result CSV ≤ 2.0e-15 (220 values per browser); package vs hand 401-point reference ≤ 1.7e-13 (1331 values); vs metafor ≤ 4.6e-13 (`KOTHA_S3R_NUMERICAL_NONREGRESSION.csv`).

Accessibility (scripted, Chrome on Linux): all controls reachable by Tab (34 distinct stops, skip link first); no unnamed controls; status, validation and import messages in polite live regions; `lang=en`; 0 of 86 text elements below WCAG AA contrast; no horizontal scroll at 640 and 320 CSS px viewport width (200 % / 400 % equivalent; the estimates table scrolls inside its own container). The scripted pass could not see the native date input's focus ring; a direct check found `:focus-visible` with a 3 px solid outline (`evidence/platform_rerun6/a11y/date_focus.json`). Screen readers, real browser zoom and OS high-contrast/forced-colours modes are **UNTESTED**. No WCAG conformance claim.

## 4. Reference comparisons

Original S3 FAIL rows are kept unchanged: bayesmeta ratio upper bound in N4/N5 (2 rows, max 4.9e-3 vs tolerance 1e-3) and RBesT posterior mixture weights at τ = 0 (9 rows, max 2.4e-4 vs 1e-4). S3 attributed both to the reference side. S3-R adds, as a dated protocol deviation (2026-11-22): the adaptive hand reference over τ ∈ (0, ∞) also misses N5 ratio_hi (2 rows, max 1.9e-3); the same quadrature restricted to τ ∈ (0, 2) reproduces the engine to ≤ 2.2e-7 (`tools/s3r_numerical/tau_trunc_diag.py`). The remaining differences in sparse/extreme cases are therefore the engine's documented truncation of HalfNormal(0.5) at 4 × scale, which shortens the upper credible bound by ≈ 0.03–0.08 % relative; they are not grid error and not only reference-side precision. The engine is frozen and was not changed; the R1 manuscript cases pass every reference.

## 5. Burden benchmark (prespecified W1–W5; `KOTHA_S3R_BURDEN_BENCHMARK.csv`, `…_METHODS.md`)

Repeat use, median of 5: analysis code lines W1 19, W2 (validator-written feature-equivalent R) 58, W3 Web 0, W4 CLI 0, W5 Web→Local→Web 0; outputs produced 3/15/15/15/15; user-entered fields 70/85/123/123/123. Protocol 2.4 criteria met for this one task and one validator. KOTHA needs **more** user-entered fields (123 vs 85), mostly per-source estimand fields. Wall times are machine time on one VM. No claim about analyst time, error rates, usability or cognitive burden is eligible without a human-participant study.

## 6. Competitors, adversarial reviews, claim eligibility

Competitor functions were exercised, not only read from READMEs (`KOTHA_S3R_COMPETITOR_FUNCTION_CHECK.md`; RBesT, bayesmeta, metafor, ClinicalBayes UI). Five adversarial reviews (`KOTHA_S3R_ADVERSARIAL_REVIEW.md`) and the claim matrix (`KOTHA_S3R_JBS_CLAIM_ELIGIBILITY.md`) keep: not a new Bayesian estimator, not the first browser borrowing tool, not shown to improve decisions or to outperform robust MAP, aggregate data only, tested in a Linux environment only.

## 7. Privacy and licences (`KOTHA_S3R_PRIVACY_AND_LICENSE_AUDIT.md`)

Verified scope (Linux browsers tested, local server): every request GET to 127.0.0.1, 0 POST bytes, no page query strings, no localStorage/sessionStorage/cookies/Cache Storage after use. UNTESTED: IndexedDB enumeration, browser extensions, enterprise proxies, any deployed copy. Licences: Pyodide MPL-2.0 (repository) vs Apache-2.0 (npm) **OPEN**; KOTHA licence (MIT proposed) not approved.

## 8. S4 readiness: READY WITH EXPLICIT LIMITATIONS

Conditions that travel with any S4 step: Windows native validation pending; Pyodide licence discrepancy open; KOTHA licence and public repository name unapproved; F10 limitation (no authenticity without a trusted job; no signing); reference FAILs and τ truncation disclosed; accessibility partial; no human-participant evidence; AE-1 unresolved. No merge, public sync, Pages deploy, PyPI/TestPyPI upload or JBS submission was done.
