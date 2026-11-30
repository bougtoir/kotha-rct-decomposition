# KOTHA S5-P — Controlled public release: report

**Verdict: RELEASE VERIFIED** (software channels C, E, G1, G2, F1, F2). Research-reproduction mirror: NOT UPDATED (outside S5-P approval; see §7).
Detailed chronology and evidence paths: `KOTHA_S5P_PUBLICATION_RECORD.md`. Decisions: `KOTHA_S5P_AUTHOR_DECISION_RECORD_C_TO_H.md` and `../software_s5l/KOTHA_S5L_AUTHOR_DECISION_RECORD.md`. Not legal advice.

## 1. Public locations (all observed, not inferred)
| Channel | URL | Built from |
|---|---|---|
| Source | https://github.com/bougtoir/kotha | `main`: b1659165 (release tree) + b9fd85b2 (DOI-only follow-up) |
| Pre-release | https://github.com/bougtoir/kotha/releases/tag/v0.2.0rc1 | tag v0.2.0rc1 -> b1659165 |
| Web app | https://bougtoir.github.io/kotha/ | Pages run 45137167073 from b1659165 |
| TestPyPI | https://test.pypi.org/project/kotha/0.2.0rc1/ | release assets, run 46353130126 |
| PyPI | https://pypi.org/project/kotha/0.2.0rc1/ | release assets, run 46353966267 |
| Zenodo | https://doi.org/10.5281/zenodo.24459449 (version); 10.5281/zenodo.24459448 (concept) | GitHub release v0.2.0rc1 |

## 2. Artefact identity
- Release assets = {wheel, sdist, SHA256SUMS}; SHA256SUMS lists exactly {wheel, sdist}; both directions of the set match, no extra file. Re-downloaded assets pass `sha256sum -c`.
- Wheel `ce09d577…0cd8` and sdist `be2efa53…55d6` are identical on GitHub, TestPyPI and PyPI (JSON digests and downloaded files). The wheel served by Pages (`downloads/`) is the same file; it was rebuilt on GitHub's runner from the public tree, which also reproduces the wheel byte for byte.
- Live `manifest.json` = `a8026732…0bfc`; all 45 listed files re-downloaded from the live site match.
- Old candidate e1f6dfc9 was not published anywhere.

## 3. Clean-environment checks (Linux, Python 3.10)
- `pip install --pre kotha==0.2.0rc1` (PyPI) and the exact pin from TestPyPI/PyPI: `kotha --version` = 0.2.0rc1, source commit b1659165; `import kotha` OK.
- CLI `validate`, `run`, `report`, `verify`: four example jobs re-run, max |diff| 0 vs shipped results, input hashes equal, `verify` = VERIFIED (a, b, c).
- Public-tree package tests: 62 passed (with jsonschema); public Tests workflow on b1659165 and b9fd85b2: Python 3.10–3.13 PASS.

## 4. Live web app (Chrome 156, Linux, synthetic/example aggregate data only)
46/46 checks PASS against https://bougtoir.github.io/kotha/: runtime self-check and engine hash, cold load, RCT-only and borrowing results equal to CPython (four examples), Stage C labels, local runner round trip with recompute-verified import, tampered/incompatible/mismatched/modified results rejected, eleven invalid-input cases, CSV errors, unsafe HTML not executed, no persistent storage, clear button, no CSP violations, self-check failure blocks results, slow-load fallback, axe-core WCAG 2.1 AA rules (automated only), keyboard skip link.
Network: 100 requests, all `GET` to `bougtoir.github.io`, none with a query string, no POST; no analysis data left the page during the session. This concerns the client only; GitHub's server-side access logs exist and are outside this audit.

## 5. Public-scope audit (fresh clone of `main`, all commits)
- No token, key or credential patterns (GitHub, PyPI, AWS, Slack, private-key blocks) in any commit; no PDF/DOCX/credential files.
- E-mail addresses appear only in verbatim third-party licence notices. Commit identity: Devin bot noreply address only.
- No patient-level data, manuscript, review links or internal logs. Residual: `docs/PROVENANCE.md` and `kotha_pkg/docs/INSTALL_WINDOWS.md` name the private `bougtoir/wip` repository (identifier only; the Windows sparse-checkout instruction cannot be followed by the public). Not a data leak; noted for a later documentation fix.
- Licences: MIT for KOTHA-original code (Copyright (c) 2026 Tatsuki Onishi); Pyodide treated as MPL-2.0 with source pointer to tag commit 0c40393d; NumPy/SciPy/OpenBLAS/reference LAPACK/libf2c notices shipped and listed (S5-L). Zenodo/DataCite record: rights "MIT License"; IsSupplementTo github.com/bougtoir/kotha/tree/v0.2.0rc1. No new unfulfilled obligation found.

## 6. Known limits (unchanged)
Linux-only QC for 0.2.0rc1; Windows Server 2022 evidence only for 0.1.0; Windows repairs not natively re-tested; Windows 11 and macOS untested; mobile = emulation; no human-user study; no superiority over robust MAP; Stage C 0.4895 < 0.5; AE-1 unresolved; 13 retained reference FAILs; Pyodide npm metadata residual; libf2c notice from mirrors (R-B2); sdist bytes not reproducible (contents are).

## 7. Not done / pending
- Research-reproduction mirror `bougtoir/kotha-rct-decomposition` (`R1`) predates the Gate 3H/3I revision (manuscript, build code and ledger file differ). Updating it is a public sync outside the S5-P approval: requires the author's decision.
- Software validation evidence (S3–S5 reports, 13 FAIL rows) is in the private bougtoir/wip repository only.
- Devin Review on PR #861: failed without job ID or logs; not counted as PASS.

## 8. Citation metadata for JBS
Onishi, Tatsuki. 2026. "KOTHA: RCT-anchored conditional borrowing workflow." Version 0.2.0rc1. Zenodo. https://doi.org/10.5281/zenodo.24459449 (DataCite record `data/raw/datacite/onishi2026kotha.json`).
