# KOTHA S5-P publication record (0.2.0rc1)

Author decisions (recorded verbatim): A=YES, B=ACCEPT WITH DOCUMENTED RESIDUALS (2026-11-23 13:12 JST);
"dは2,ほかはyes" (2026-11-23 16:17 JST) => C, E, F1, F2, G1, G2, H = YES; D = D2 (no merge of bougtoir/wip PR stack;
the S5-L export is the public source of truth). Bound to the S5-L candidate in
`docs/software_s5l/KOTHA_S5L_AUTHOR_DECISION_RECORD.md`.

## C — public repository (DONE)
- Repository `bougtoir/kotha` created empty/public by the author (2026-11-23 ~17:01 JST).
- Pushed staged tree unchanged: `main` = `b1659165b6ba2ecb1dae0fe41c5ddca069724188` (exported from wip `4a22e010`).
- Fresh clone check: 86/86 files match `docs/EXPORT_MANIFEST.csv` (bytes + SHA-256); only `docs/EXPORT_MANIFEST.csv`
  and `docs/PROVENANCE.md` are outside the manifest (by design). Engine SHA-256 `7b7d07f4…a2e7ef` unchanged.
- Tests workflow run 45135415372: PASS on Python 3.10–3.13 (log: `evidence/remote_repo/`).
- Integration token could not enable Pages, create environments, enable private vulnerability reporting, or dispatch
  workflows (HTTP 403); those steps are performed by the author.

## D — D2 (recorded)
No PR in bougtoir/wip was merged.

## E — GitHub Pages (DONE, verified)
- Pages source set to GitHub Actions by the author; workflow `pages.yml` dispatched by the author; run 45137167073 PASS.
  Build step: "45 files OK; engine 7b7d07f4… commit b1659165…".
- Live URL https://bougtoir.github.io/kotha/ : live `manifest.json` SHA-256
  `a802673234f2bea1014a2dc5abb2c39115835c5418360012fe40366cec790bfc` (identical to the S5-L staged build);
  all 45 listed files re-downloaded from the live site match their manifest SHA-256 (checked 2026-11-23T08:18Z).
- Chrome 156 smoke against the live URL (`webapp/tests/browser_smoke.py`, CLI = S5-L wheel `ce09d577…0cd8`):
  46/46 PASS, 0 console errors, 100 requests all GET to bougtoir.github.io (no third-party requests).
- Scope: Linux desktop Chrome only against the live site. Other browsers/devices, screen readers, real mobile devices,
  and human usability were not tested on the live site.

## G1 — tag and pre-release (DONE)
- Annotated tag `v0.2.0rc1` -> commit `b1659165…` (verified via API); pre-release https://github.com/bougtoir/kotha/releases/tag/v0.2.0rc1
  with exactly `kotha-0.2.0rc1-py3-none-any.whl` (`ce09d577…0cd8`), `kotha-0.2.0rc1.tar.gz` (`be2efa53…55d6`), `SHA256SUMS`.
  Re-downloaded assets pass `sha256sum -c`. Live Pages wheel download is the same wheel (`ce09d577…`).
- Release notes: `RELEASE_NOTES_v0.2.0rc1.md` (this directory).

## G2 — Zenodo
- Zenodo release webhook on bougtoir/kotha observed by the author (screenshot, "Last delivery was successful") before the release.
- zenodo.org returns HTTP 403 ("unusual traffic") to this VM; the author reported the DOI from the Zenodo GitHub page
  (screenshot `evidence/release/zenodo_github_screenshot_author.png`).
- Independently verified via DataCite API (2026-11-23, `evidence/release/datacite_10.5281_zenodo.24459449.json`):
  version DOI 10.5281/zenodo.24459449, state `findable`, version `0.2.0rc1`, IsSupplementTo
  `github.com/bougtoir/kotha/tree/v0.2.0rc1`, IsVersionOf concept DOI 10.5281/zenodo.24459448.
- Runbook G.4 follow-up: DOI added to `CITATION.cff`, `kotha_pkg/CITATION.cff` (cffconvert-valid) and README in wip
  `241829fd`, exported by `release/export_public_tree.py` (D2 route) and pushed as public commit `b9fd85b2` on top of
  `b1659165`. Diff = those 3 files + their `EXPORT_MANIFEST.csv` rows + `PROVENANCE.md` source commit. Tests workflow
  run 46354409766 PASS. Tag `v0.2.0rc1`, release assets, PyPI files and the deployed Pages site remain built from `b1659165`
  (Pages not redeployed).

## F1 — TestPyPI (DONE, verified)
- Environment `testpypi` with required reviewer bougtoir; first duplicate run 46353095506 cancelled by the author;
  run 46353130126 approved by the author, PASS (trusted publishing/OIDC, PEP 740 attestations generated).
- TestPyPI JSON (`evidence/testpypi/testpypi_kotha_0.2.0rc1.json`): wheel `ce09d577…0cd8`, sdist `be2efa53…55d6` — identical
  to the GitHub release assets.
- Fresh venv install from TestPyPI (deps from PyPI): downloaded wheel SHA-256 `ce09d577…`; `kotha --version` reports
  source commit `b1659165…`; four example jobs re-run: results max |diff| 0 vs shipped examples, input hashes equal, and
  `kotha verify` = VERIFIED (a, b, c); package tests from the public tree: 61 passed, 1 skipped (Linux, Python 3.10).

## F2 — PyPI (DONE, verified)
- Environment `pypi` with required reviewer bougtoir; run 46353966267 approved by the author, PASS (trusted publishing,
  attestations generated). https://pypi.org/project/kotha/0.2.0rc1/
- PyPI JSON (`evidence/pypi/pypi_kotha_0.2.0rc1.json`): wheel `ce09d577…0cd8`, sdist `be2efa53…55d6` — identical to the
  GitHub release and TestPyPI.
- Fresh venv `pip install kotha==0.2.0rc1` from PyPI: downloaded wheel `ce09d577…`; `kotha --version` source commit
  `b1659165…`; four example jobs: max |diff| 0, input hashes equal, `kotha verify` VERIFIED (a, b, c); package tests
  from the public tree with jsonschema installed: 62 passed (Linux, Python 3.10).

## H — JBS software statement (DRAFT prepared)
- `KOTHA_S5P_JBS_SOFTWARE_STATEMENT_DRAFT.md`: draft text from SUPPORTED matrix rows only (PARTIAL rows with mandatory
  qualifiers); rows 13/14 updated to SUPPORTED with evidence. Not inserted into any manuscript file; no submission.

Limitations unchanged: Windows 11/macOS untested; Windows repairs not natively re-tested; no human-user study;
no superiority over robust MAP; Stage C 0.4895 < 0.5; AE-1 unresolved; 13 retained reference FAILs; npm metadata residual
(Pyodide) and libf2c secondary-evidence residual (R-B2).
