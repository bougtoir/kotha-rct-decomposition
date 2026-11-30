# KOTHA S5 — Author approval card (one decision per line)

Nothing below has been done. Each action needs its own explicit YES in a later message. Default for every line: **PENDING = NO**.

| # | Decision | Exact object | Answer |
|---|---|---|---|
| A | Adopt MIT for KOTHA-original code and the line `Copyright (c) 2026 Tatsuki Onishi` (confirm no employer/university/funder holds the rights) | `LICENSE`, `kotha_pkg/LICENSE` in staged commit `e1f6dfc9` | YES / NO |
| B | Accept the Pyodide metadata discrepancy (npm 0.26.4 says Apache-2.0; repository LICENSE and upstream fix say MPL-2.0) and the targeted (not symbol-level) WASM component check — or HOLD the web build | Licence audit §5–6, residuals R1/R2 | ACCEPT / HOLD |
| C | Create public repository `bougtoir/kotha` and push the staged tree unchanged (commit is authored as the Devin bot; re-committing under your own name changes the source commit and requires a rebuild/recheck) | staged commit `e1f6dfc9e29a03c62b294179408547186e03f66f` (79 files + 2 provenance files) | YES / NO |
| D | Source-of-truth route: D1 merge PRs #854→#855→#856→#857→#858→S5 in order, or D2 keep them unmerged and treat the S5 export (`bougtoir/wip` `81265e16`) as the reviewed release-export route | PR stack / `docs/PROVENANCE.md` | D1 / D2 / NO |
| E | Enable GitHub Pages and run the manual Pages workflow once | `.github/workflows/pages.yml` (workflow_dispatch only) | YES / NO |
| F1 | Upload 0.2.0rc1 to **TestPyPI** via trusted publishing | wheel `af533b03…4c57`, sdist `398aad5a…e06a` | YES / NO |
| F2 | Upload 0.2.0rc1 to **production PyPI** (irreversible version number) | same files | YES / NO |
| G1 | Create public tag `v0.2.0rc1` and GitHub pre-release with wheel, sdist, `SHA256SUMS` | runbook §G | YES / NO |
| G2 | Switch on Zenodo archiving for `bougtoir/kotha` (automatic deposit on release); DOI recorded only after the deposit exists | `.zenodo.json` | YES / NO |
| H | Authorise a later JBS Gate 3I software statement, limited to SUPPORTED rows of the claim matrix and only after public release is verifiable | `KOTHA_S5_JBS_CLAIM_EVIDENCE_MATRIX.md` | YES / NO |

Dependencies: C needs A. E needs A, B=ACCEPT, C. F needs A, C, G1. G2 needs G1. H needs C and at least one of E/F/G done.
If B = HOLD: C, F and G can still proceed with the Python package only, after removing the web build from the release scope (runbook to be revised).

Fixed limitations that apply to every YES: Windows 11 and macOS untested; 0.2.0rc1 Windows fixes not re-run on Windows; no human-user study; no claim that KOTHA outperforms robust MAP; Stage C criterion not met (0.4895 < 0.5); AE-1 unresolved.
