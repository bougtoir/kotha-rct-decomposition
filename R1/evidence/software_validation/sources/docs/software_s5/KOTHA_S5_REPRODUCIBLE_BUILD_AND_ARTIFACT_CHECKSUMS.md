# KOTHA S5 — Reproducible build and artefact checksums

## Inputs

| Item | Value |
|---|---|
| Development export commit (`bougtoir/wip`) | `81265e16a1240678a44e60ec1462e70968699c4b` (branch `devin/1795371100-kotha-software-s5`) |
| Export script | `rct-decomposition/R1/release/export_public_tree.py` (from `git archive`; committed content only) |
| Staged public tree | single commit `e1f6dfc9e29a03c62b294179408547186e03f66f`, 81 tracked files, 0 uncommitted changes |
| Export manifest | `docs/EXPORT_MANIFEST.csv` (79 rows: path, bytes, SHA-256, origin), SHA-256 `60f966e264b2c2fedda7cad4baf44738df14bb39896f61e051a53d7a41978e07`; copy: `KOTHA_S5_RELEASE_TREE_MANIFEST.csv` |
| Frozen engine | `7b7d07f4bf6e29833ea869e82db5141258a8408682aa2f3ddd1e6059a8a2e7ef` (`code/` and `kotha_pkg/src/kotha/_engine/` byte-identical) |
| Pyodide runtime | 0.26.4, eight files supplied with `--runtime-dir`, each SHA-256-checked against `ACQUISITION_LEDGER_S2.csv` |
| Build command | `SOURCE_DATE_EPOCH=$(git log -1 --format=%ct) python webapp/build.py --runtime-dir DIR` (SOURCE_DATE_EPOCH = 1795373054) with Python 3.12, setuptools ≥ 77, build ≥ 1 |

## Artefacts (built from the staged commit)

| File | SHA-256 |
|---|---|
| `kotha-0.2.0rc1-py3-none-any.whl` | `af533b03413ece70ff74493e676b2e0ee355a88a4413664396c234afbe444c57` |
| `kotha-0.2.0rc1.tar.gz` | `398aad5aaa0219a4724f125a0d17d1ac67f462665e39d01cd137825150eae06a` |
| web `manifest.json` (39 files, 79322010 bytes in `webapp/dist/`) | `0240dbf2e57b6c3b53ce671280f8bda6f61d9e7cc714a0eb5df1551ca8c2fa25` |
| web `py/kotha-src.zip` | `47ebf5686569e32c345978b4e4d7fa11f4588a01b7dc35b35b4930b20e8369f3` |
| web `downloads/kotha-0.2.0rc1-py3-none-any.whl` | `af533b03413ece70ff74493e676b2e0ee355a88a4413664396c234afbe444c57` (identical to the wheel above) |

Embedded identity: wheel `_build_info.json` = `{"source_commit": "e1f6dfc9…", "source_dirty": false, "built_at": "1795373054"}`;
web `manifest.json` source_commit `e1f6dfc9…`, source_dirty false; `kotha --version` →
`kotha 0.2.0rc1 (source commit e1f6dfc9e29a03c62b294179408547186e03f66f)`. `twine check`: PASSED for both files.

## Rebuild check (independent clone of the staged repository, same SOURCE_DATE_EPOCH)

| Artefact | Result |
|---|---|
| wheel | byte-identical |
| web build (all 39 files incl. manifest and bundled wheel) | byte-identical |
| sdist | contents identical (`diff -r` of extracted trees), archive bytes differ (tar member mtimes come from checkout time). The release uses the exact sdist listed above. |
| Without SOURCE_DATE_EPOCH | wheel bytes differ (zip timestamps), contents identical; hence the Pages workflow sets SOURCE_DATE_EPOCH from the commit |

## Earlier fresh-checkout reconciliation (S4 head `02af73ff`)

Sparse clone under `core.autocrlf=true` and `false`: engine (both copies) and the 869-entry ledger `291aca4a…cdf0`
byte-identical; raw acquisition ledger 155/155 available files match (10 rows refer to files outside the sparse
checkout); no CRLF in tool/test files. The `package_audit.sh` exit code 1 in that run was caused by running the
audit in a fresh clone before any build: its first step `sha256sum dist/*` failed because `dist/` did not exist
(log: `sha256sum: 'dist/*': No such file or directory`). This is a usage-order issue of a development script, not a
package defect; the script is not part of the public tree. The equivalent checks were rerun on the staged artefacts above.
