# KOTHA Software Gate S2 — Master report (dual-access implementation, internal QC only)

**Verdict: READY FOR S3 WITH REDUCED SCOPE.**

Both access paths (static browser app on self-hosted Pyodide; installable Python package/CLI/local runner) run the unchanged frozen R1 engine, and the browser→local→browser JSON handoff works. All prespecified internal checks passed within the S1 tolerances. Scope is reduced because only desktop Chrome 156 on Linux and CPython 3.10 on Linux were exercised; Firefox, Safari, mobile, Windows and macOS are untested and are not claimed. This is S2 internal testing, not S3 independent validation.

## Source control

| Item | Value |
|---|---|
| Repository / branch | `bougtoir/wip` / `devin/1795327294-kotha-software-s2` |
| Base (S1, PR #855 head) | `37afa54e2f9cbcbca1c4d12dc6b65e1360ed3037` (stacked on Gate 3H `694855889`) |
| Implementation commit | `8f780b7c16cc3db0b7ab69e798cab1243cb19c2c` |
| Tested build commit (source of all S2 QC artefacts) | `fc5753d4bcc02528e97f35ad75eed9f8bb9b7daf` (`source_dirty: false`) |
| Devin Review fixes (in tested build) | `9eaeb4ef1` escape study counts in reports; `cb55deca9` settings-less job reopen and Stage C draft notes; `fc5753d4b` `build.py --fetch-runtime` for clean clones |
| Later commits | documentation/QC evidence only; `git diff fc5753d4b..HEAD -- R1/kotha_pkg/src R1/webapp/src R1/code` must be empty (checked in the S3 handoff) |
| Frozen engine `R1/code/kotha_borrow.py` SHA-256 | `7b7d07f4bf6e29833ea869e82db5141258a8408682aa2f3ddd1e6059a8a2e7ef` (unchanged; byte-identical copy in wheel, sdist and browser ZIP) |
| PR #854 / #855 | not modified, not merged |

Not done (stop rule): no merge, no public mirror sync, no `bougtoir/kotha` creation, no GitHub Pages deployment, no PyPI/TestPyPI upload, no Zenodo, no JBS manuscript/response/cover-letter edits, no submission.

## What is live (computed at run time by the frozen engine)

| Endpoint | Web (Pyodide worker) | Python package |
|---|---|---|
| Validate job / CSV | live | `kotha validate`, `kotha.validate_job` |
| RCT-only result (shown first) | live | `kotha.rct_only_summary`, in every result |
| Robust MAP w=0.2/0.5/0.8, fixed-alpha grid, NPP, tipping alpha | live | `kotha run`, `kotha.run_analysis` |
| Printable HTML report | live (rendered by `kotha.report` in Pyodide) | `kotha report`, `kotha run --report` |
| Job export / result import + integrity check | live | `kotha verify`, `kotha hash` |

Nothing is precomputed for display. The four `examples/*_result.json` files are CPython reference outputs used only for the browser start-up self-check and for loading example jobs; they are never displayed as live results.

## Internal QC summary (details in the linked reports)

| Check | Threshold | Result |
|---|---|---|
| Browser self-check at start-up (134 values) | ≤1e-10 | max diff 0 |
| Browser vs CPython, 4 fixtures | ≤1e-10 | max 2.0e-15; input hashes equal |
| CPython package vs R1 empirical outputs (statins, magnesium) | ≤1e-9 | max 2.2e-16 |
| Tipping alpha vs R1 | exact | exact (statins 0.91/0.70; magnesium 0.77/0.66) |
| bayesmeta 3.5 (log scale) | ≤1e-3 | max 3.4e-4 |
| RBesT 1.12.0 robust MAP | ≤1e-4 | max 3.5e-5 |
| Fresh-venv wheel CLI vs fixtures | identical | max diff 0 |
| Package test suite | all pass | 40 passed |
| Browser smoke (Chrome 156) | all pass | 46/46 passed |
| Network during browser use | same origin only | 84 requests, 1 host (127.0.0.1) |
| Persistent browser storage | none | localStorage/sessionStorage/IndexedDB/Cache/cookies all 0 |
| axe-core 4.10.2 WCAG 2.0/2.1 A/AA rules | 0 violations | 0 violations; `color-contrast` incomplete |

## Reports

- `KOTHA_S2_ARCHITECTURE_AND_SCHEMA.md` — architecture, contract, hashing, field dictionary, method mapping
- `KOTHA_S2_NUMERICAL_QC.md` — numerical equivalence and negative tests
- `KOTHA_S2_WEBAPP_QC.md` — browser behaviour, performance, accessibility
- `KOTHA_S2_PRIVACY_AND_LICENCE_AUDIT.md` — network/storage/CSP audit and third-party licence ledger
- `KOTHA_S2_PYPI_BUILD_AUDIT.md` — wheel/sdist build, metadata, fresh install, name availability
- `KOTHA_S2_LIMITATIONS.md` — untested items and claims that must not be made
- `KOTHA_S2_QUICKSTART.md` — browser and local-runner steps, CLI, API
- `KOTHA_S2_S3_VALIDATION_HANDOFF.txt` — what S3 must test independently
- `KOTHA_S3_VALIDATION_HANDOFF.txt` — what S3 must verify independently
- `KOTHA_S2_EXAMPLE_DATA_SOURCE_LEDGER.csv`, `KOTHA_S2_WEBAPP_DIST_MANIFEST.json`

## Scientific position (unchanged)

KOTHA is a decision/reporting workflow, not a novel Bayesian estimator; every computation is a call into the frozen R1 engine (normal–normal random effects, HalfNormal(0.5) tau prior, fixed/normalised power prior, robust MAP). In R1, KOTHA showed no net decision advantage over robust MAP with the same observable screen, and the prespecified Stage C beneficial-borrowing threshold failed (0.4895 < 0.5). Both statements are displayed on every screen and in every report. AE-1 remains unresolved.

## Author decisions required before any publication step (not before S3)

1. Approve MIT for original KOTHA code (third-party notices kept; see licence audit, including the Pyodide MPL-2.0 vs npm Apache-2.0 declaration discrepancy).
2. Approve the distribution name `kotha` and repository name `bougtoir/kotha` (both unclaimed at 2026-11-22T06:35Z; nothing reserved).
3. Approve S3 scope (independent validator, browsers/OS to add, offline-after-caching test, usability protocol).
