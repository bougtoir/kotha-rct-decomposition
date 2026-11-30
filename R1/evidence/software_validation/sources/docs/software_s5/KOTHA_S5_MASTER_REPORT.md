# KOTHA Software Gate S5 — master report (controlled public-release preparation)

**S5 verdict: READY FOR AUTHOR RELEASE APPROVAL WITH EXPLICIT LIMITATIONS.**
Nothing has been published: no `bougtoir/kotha` repository, no GitHub Pages site, no TestPyPI/PyPI upload, no tag/release, no Zenodo deposit or DOI, no merge, no JBS change.

| Item | Value |
|---|---|
| Development branch | `bougtoir/wip` `devin/1795371100-kotha-software-s5` (base `02af73ff`, S4 HEAD / PR #858) |
| Export commit (code) | `81265e16a1240678a44e60ec1462e70968699c4b` |
| Staged public tree | commit `e1f6dfc9e29a03c62b294179408547186e03f66f` (81 files), delivered as `kotha_staged_repo.bundle` |
| Version | 0.2.0rc1 (no engine or numerical change since S4) |
| Frozen engine SHA-256 | `7b7d07f4bf6e29833ea869e82db5141258a8408682aa2f3ddd1e6059a8a2e7ef` |
| Numerical ledger | `291aca4a0d47deeaa82304d80fa8e13103315097b8aac958cb1de12a50edcdf0`, 869 entries, byte-identical |
| Wheel / sdist SHA-256 | `af533b03…4c57` / `398aad5a…e06a` (`SHA256SUMS`) |
| AE-1 | unresolved (Stage C beneficial-borrowing criterion 0.4895 < 0.5) |
| Testing platform | Linux only |

## 1. What S5 changed (no engine change)

- `NOTICES.md` + 8 new upstream licence files for components compiled into `pyodide.asm.wasm` (expat, HACL*, libffi, hiwire, zlib, bzip2, musl, LLVM libc++/compiler-rt); evidence persisted in `data/raw/software_s5/` (18 files, ledger with URL, UTC time, size, SHA-256).
- `kotha --version` shows the source commit; web footer, result metadata and release notes already/now show version + source commit.
- Release-facing wording: MIT text without "proposed" header (adoption pending card A), README/CHANGELOG/CITATION in publishable form.
- `release/export_public_tree.py` (git-archive export with provenance and per-file manifest) and `release/public_root/` (root README, LICENSE, SECURITY, CITATION, `.zenodo.json`, workflows: tests on push/PR, Pages and PyPI manual only, actions pinned by SHA, OIDC, no secrets).
- Pages workflow sets SOURCE_DATE_EPOCH from the commit (byte-reproducible wheel and web build).
- Test harness `webapp/tests/browser_smoke.py`: stale `srcdoc` check replaced by a frame-DOM check.
- Devin Review round on PR #859 (2 findings, both fixed; tree re-staged from `81265e16`, rebuilt and re-run through the full Linux QC): `pypi.yml` now refuses to publish any downloaded release file not listed in `SHA256SUMS` (previously an unlisted extra wheel would be uploaded unchecked); `export_public_tree.py` resolves relative output/manifest paths before changing to the repository root. The earlier staged commit `13d6e588` is superseded.

## 2. Results

| Area | Result | Report |
|---|---|---|
| Release-input reconciliation | PR chain #854→#858→S5 linear; autocrlf true/false byte checks pass; raw ledger 155/155; no KOTHA tags/releases; `kotha` free on PyPI/TestPyPI, `bougtoir/kotha` free (not reserved) | `KOTHA_S5_REPRODUCIBLE_BUILD_AND_ARTIFACT_CHECKSUMS.md` |
| Licences | all identified components have notices; residuals R1 (Pyodide metadata) and R2 (targeted WASM check) for card B; no LEGAL HOLD | `KOTHA_S5_LICENSE_AND_THIRD_PARTY_AUDIT.md` |
| Security/privacy | no credentials, patient data, private files, machine paths; same-origin only; CSP `default-src 'self'` | `KOTHA_S5_SECURITY_PRIVACY_AUDIT.md` |
| Python 3.10–3.13 × wheel/sdist | 8/8: 66 tests pass, engine hash ok, F0–F9 rejected, F10 limit as documented, numbers max 2.2e-15 | `KOTHA_S5_NUMERICAL_AND_SEMANTIC_QC.md` |
| Browsers (6 Linux profiles) | 11/11 cases each; F0–F9 rejected; GET same-origin only; storage empty; 0 console errors; Chrome smoke 46/46 incl. Web→CLI→Web round trip | same |
| Numerical references | 4,477 comparisons; same 13 FAIL rows as S4, unmasked | same |
| Reproducible build | wheel + web build byte-identical on rebuild; sdist identical content, archive bytes differ | checksums report |
| Adversarial review | BLOCKER: none | `KOTHA_S5_ADVERSARIAL_REVIEW.md` |

## 3. Limitations (apply to any release)

1. Windows 11 and macOS untested; 0.2.0rc1 Windows fixes not natively re-tested (0.1.0 ran on Windows Server 2022 with 8 FAIL, since repaired on Linux).
2. Mobile results are emulations; screen reader, native zoom, OS high contrast untested; no accessibility-compliance claim.
3. No human-participant evidence (usability, time, errors). 0 vs 58 authored code lines is an engineering measure; KOTHA needs 123 input fields (manual 85, basic Bayesian 70).
4. No net decision advantage over robust MAP + the same screen; KOTHA is a workflow, not an estimator.
5. F10: an edited Stage C with consistent recomputation is detectable only with the original job; hashes do not show authorship.
6. Licence residuals R1/R2; this audit is not legal advice.
7. sdist archive bytes not reproducible (content is).
8. `CITATION.cff`/README point to `https://github.com/bougtoir/kotha`, valid only after card C.

## 4. Not done by rule

The `wip-bougtoir-push-sync-to-repos` skill asks for public sync; S5 forbids it, so nothing was pushed outside `bougtoir/wip`.

## 5. Next step

Author answers `KOTHA_S5_AUTHOR_APPROVAL_CARD.md` (A–H, each separately). Execution follows `KOTHA_S5_PUBLICATION_RUNBOOK.md` only for lines answered YES.
