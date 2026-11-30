# KOTHA S5-L — QC and diff

All QC on Linux (Ubuntu VM). No public action of any kind was taken.

## 1. Provenance

| Item | S5 (prior) | S5-L (this gate) |
|---|---|---|
| `bougtoir/wip` export commit | `81265e16a1240678a44e60ec1462e70968699c4b` | `4a22e01025f66896ff5b4cdef05663d844718f21` (branch `devin/1795396430-kotha-s5l-licence`) |
| Staged public-tree commit | `e1f6dfc9e29a03c62b294179408547186e03f66f` (81 files) | `b1659165b6ba2ecb1dae0fe41c5ddca069724188` (88 files; local only, not pushed anywhere public) |
| Version | 0.2.0rc1 | 0.2.0rc1 (unchanged) |
| Frozen engine SHA-256 | `7b7d07f4bf6e29833ea869e82db5141258a8408682aa2f3ddd1e6059a8a2e7ef` | identical (root copy = package copy = wip copy) |
| Scientific ledger `results/numerical_ledger_R1.json` | `291aca4a0d47deeaa82304d80fa8e13103315097b8aac958cb1de12a50edcdf0`, 869 entries | identical, 869 entries |

S5 candidate was re-checked before changes (engine/ledger bytes as above). Its artifacts are **not** reused for the
new candidate: S5-L changed shipped notice files, so the S5 checksums are invalidated.

## 2. Diff (`81265e16..4a22e010`, R1 subtree)

Release-relevant (11 files, +1,914/−6): `webapp/third_party/NOTICES.md` (rewritten sections; internal path removed),
6 new notice files (`numpy_1.26.4_LICENSES_bundled.txt`, `numpy_1.26.4_bundled_component_licences.txt`,
`scipy_1.12.0_LICENSES_bundled.txt`, `scipy_1.12.0_bundled_component_licences.txt`,
`openblas_0.3.26_lapack-netlib_LICENSE`, `libf2c_clapack-3.2.1_Notice`), new `webapp/tests/test_notices.py`,
`release/export_public_tree.py` (+1 include), `release/public_root/.github/workflows/tests.yml` (+test file),
`release/public_root/README.md` (licence sentence). Evidence only: 82 files under `data/raw/software_s5l/`.
No change to engine, package source, web app source, examples, schemas, scientific outputs or manuscript.

## 3. Artifacts and checksums (S5-L candidate)

| Artifact | SHA-256 | Prior S5 value |
|---|---|---|
| wheel `kotha-0.2.0rc1-py3-none-any.whl` | `ce09d577d893518e3f0fed3149cc1e0834c772826b6caa3146f3fe3f21ec0cd8` | `af533b03…4c57` (invalid for S5-L) |
| sdist `kotha-0.2.0rc1.tar.gz` | `be2efa539576ff32fe7960f7b61283439476abd5d5048bc5d88e7a055dbb55d6` | `398aad5a…e06a` (invalid for S5-L) |
| web `manifest.json` | `a802673234f2bea1014a2dc5abb2c39115835c5418360012fe40366cec790bfc` | — |
| web `py/kotha-src.zip` | `273f9d1927234356c8ad92cf610efd21d54c74883c664085869d10dee0a8e0b8` | — |
| git bundle of staged tree | `4fb228750aded7cd02b328c68e4c0ac772fee092c2f95ff02e6d3de28bc3fce0` | `903ce37e…889c` (invalid for S5-L) |

Content differences vs S5 artifacts: wheel and `kotha-src.zip` differ only in `kotha/_build_info.json`
(source commit and build timestamp) and the wheel `RECORD`; all Pyodide/NumPy/SciPy/OpenBLAS runtime files in the
web build are byte-identical to S5; `third_party/` gains the 6 notice files (21 files total).

## 4. Tests

| Test | Result |
|---|---|
| Python 3.10.12 / 3.11.18 / 3.12.16 / 3.13.18 × wheel / sdist (8 envs): pytest + `kotha run`/`verify` + engine hash | **8/8 pass, 70 tests each** (66 S5 + 4 new notice tests) |
| `webapp/tests/test_notices.py` + `test_build.py` on staged tree | 8 passed |
| `twine check` wheel + sdist | PASSED |
| Independent rebuild from clone of staged tree (same `SOURCE_DATE_EPOCH`) | wheel byte-identical; `webapp/dist` byte-identical; sdist bytes differ (known, S5 residual) with identical contents |
| Chrome desktop smoke (`webapp/tests/browser_smoke.py`, served build) | **46/46 PASS**, 0 console errors, only same-origin GETs |
| Numerical reference comparisons (4,477) and 6-browser matrix | not re-run: engine, package code, web code and runtime unchanged; S5 results carried over (incl. 13 retained FAILs) |

Evidence: `evidence/pymatrix/`, `evidence/browser_smoke/`, `evidence/dist/SHA256SUMS_kotha_pkg`,
`evidence/EXPORT_MANIFEST_b1659165.csv`, `evidence/rebuild.log`.

## 5. Limitations carried forward unchanged

Windows 11 and macOS untested; 0.2.0rc1 Windows repairs not natively re-tested; no human-user study; no claim of
superiority over robust MAP; Stage C 0.4895 < 0.5; AE-1 unresolved; 13 retained reference FAILs
(bayesmeta 2, RBesT 9, N5 Hquad 2); mobile results are emulations; staged-tree commit authored by the Devin bot.
