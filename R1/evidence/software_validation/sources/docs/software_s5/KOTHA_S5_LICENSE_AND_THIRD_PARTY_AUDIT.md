# KOTHA S5 — Licence and third-party audit

Scope: the staged public tree (`bougtoir/kotha` proposal, staged commit `e1f6dfc9e29a`, exported from
`bougtoir/wip` `81265e16a124`) and its wheel, sdist and static web build. This is a targeted engineering
audit, **not legal advice**.

## 1. KOTHA-original code

| Item | Finding |
|---|---|
| Proposed licence | MIT (standard text, `LICENSE` at repository root and `kotha_pkg/LICENSE`, byte-identical) |
| Copyright line | `Copyright (c) 2026 Tatsuki Onishi` — taken from existing repository metadata (`pyproject.toml` authors, `CITATION.cff`, S2–S4 `LICENSE`). Whether an employer, university or funder holds rights in this work is **not documented in the repository**; the author must confirm (approval card A). |
| Scope | Applies to original KOTHA files only. `README.md` and `kotha_pkg/README.md` state that third-party components keep their own licences. The frozen engine `kotha_borrow.py` is KOTHA-original R1 study code. |
| Change in S5 | The "PROPOSED – pending author approval" header line was removed so that the staged tree is in the form that would be published. Adoption takes effect only if card A = YES; if NO, the staged tree must not be published. |

## 2. Python package (wheel/sdist)

Contains only KOTHA-original files (16 module/schema/engine files + dist-info; sdist adds tests and examples).
Runtime dependencies NumPy and SciPy are installed by pip, not redistributed. No third-party code is vendored.

## 3. Static web build — redistributed third-party files

All files are redistributed unmodified; every one is SHA-256-checked against `data/raw/software_s2/ACQUISITION_LEDGER_S2.csv` at build time.

| Component | Version | Licence | Notice shipped in `third_party/` | Status |
|---|---|---|---|---|
| Pyodide (`pyodide.js`, `pyodide.asm.js`, `pyodide.asm.wasm`, `pyodide-lock.json`) | 0.26.4 | MPL-2.0 (repository `LICENSE` at tag 0.26.4) | `pyodide_0.26.4_LICENSE` + source location in `NOTICES.md` | Residual R1 (below) |
| CPython stdlib (`python_stdlib.zip`) and interpreter in the WASM | 3.12.1 | PSF-2.0 + bundled-code notices | `cpython_3.12.1_LICENSE`, `cpython_3.12.1_Doc_license.rst` | notice present |
| NumPy (Pyodide wheel) | 1.26.4 | BSD-3-Clause (+ nested notices inside the wheel) | `numpy_1.26.4_LICENSE.txt` | notice present |
| SciPy (Pyodide wheel) | 1.12.0 | BSD-3-Clause (+ nested notices inside the wheel) | `scipy_1.12.0_LICENSE.txt` | notice present |
| OpenBLAS (`openblas-0.3.26.zip`, only `libopenblas.so`) | 0.3.26 | BSD-3-Clause | `openblas_0.3.26_LICENSE` (supplied by KOTHA; archive has none) | notice present |
| Emscripten runtime (JS glue) | 3.1.58 | MIT / UIUC-NCSA | `emscripten_3.1.58_LICENSE` | notice present |

## 4. Targeted check of components compiled into `pyodide.asm.wasm` (new in S5)

Method: Pyodide 0.26.4 build files (`Makefile.envs`: `PYVERSION 3.12.1`, `PYODIDE_EMSCRIPTEN_VERSION 3.1.58`;
`cpython/Makefile`; `cpython/Setup.local`), Emscripten 3.1.58 port definitions (`tools/ports/zlib.py`,
`bzip2.py`) and `strings` on the binary (e.g. "deflate 1.2.13 Copyright 1995-2022 Jean-loup Gailly and Mark Adler",
bzip2 messages, libffi and expat symbols). Upstream texts persisted with URL, UTC time, size and SHA-256 in
`data/raw/software_s5/ACQUISITION_LEDGER_S5.csv` (18 files).

| Component | Pin | Licence | Notice added in S5 |
|---|---|---|---|
| Expat (in CPython) | CPython 3.12.1 | MIT | `cpython_3.12.1_Modules_expat_COPYING` |
| HACL* (hashlib algorithms in CPython) | rev 521af282 | Apache-2.0 (repo `LICENSE`; no `NOTICE` file at that revision) | `hacl-star_521af282_LICENSE` |
| libffi (`_ctypes`) | f08493d2 | MIT | `libffi_f08493d2_LICENSE` |
| hiwire | 49f3450e | MPL-2.0 (text identical to Pyodide `LICENSE`) | covered by `pyodide_0.26.4_LICENSE` |
| zlib (Emscripten port) | 1.2.13 | zlib | `zlib_1.2.13_LICENSE` |
| bzip2 (Emscripten port) | 1.0.6 | bzip2 BSD-style | `bzip2_1.0.6_LICENSE` |
| musl libc (Emscripten) | 3.1.58 | MIT | `emscripten_3.1.58_musl_COPYRIGHT` |
| LLVM libc++/libc++abi/compiler-rt | 3.1.58 | Apache-2.0 WITH LLVM-exception | `emscripten_3.1.58_libcxx_LICENSE.TXT` |

Not built into the core binary (`Setup.local` *disabled*): `_sqlite3`, `_ssl`, `_lzma`, `_hashlib`, `_uuid`, `pwd`.
KOTHA loads only `numpy` and `scipy` (and their dependency `openblas`) as Pyodide packages.

## 5. Pyodide metadata discrepancy

- Tag 0.26.4 repository `LICENSE`: MPL-2.0 (16,725 bytes, SHA-256 `1f256eca…f1d5`).
- Tag 0.26.4 `src/js/package.json` and npm registry metadata for `pyodide@0.26.4`: `"license": "Apache-2.0"`.
- Upstream commit `00c83747c89271cb67d9de0b1668950f10f50c51` (2025-06-03, PR #5680: "We are MPL licensed not Apache licensed") changed the field to MPL-2.0. Evidence: `data/raw/software_s4/pyodide_licence_evidence/` (ledger `ACQUISITION_LEDGER_S4.csv`).
- Pyodide 0.26.4 has no `NOTICE` file (HTTP 404, S4 fetch log).
- Treatment: MPL-2.0 applied (the stricter of the two for redistribution); MPL-2.0 §3.2 conditions for distributing the executable form (inform recipients of the Source Code Form and how to obtain it; licence text) are met by `NOTICES.md` and `pyodide_0.26.4_LICENSE`.

## 6. Residuals for author decision (approval card B)

| ID | Residual | Classification |
|---|---|---|
| R1 | Published 0.26.4 npm/package metadata still says Apache-2.0; resolved upstream in favour of MPL-2.0 | NONBLOCKER WITH LIMITATIONS (author acceptance required) |
| R2 | WASM check is targeted (build files + strings), not a symbol-level or SBOM audit; a component not identified here could lack a notice | NONBLOCKER WITH LIMITATIONS (author acceptance required) |
| R3 | Copyright owner taken from repository metadata; possible institutional rights not documented | Author confirmation (card A) |

No LEGAL/LICENCE HOLD is declared: no identified component lacks a notice and no identified licence condition is unmet.
If the author does not accept R1/R2, choose HOLD on card B; the Python package (no third-party code) could then be released without the web build.

Test-only tools (not redistributed): Playwright (Apache-2.0), axe-core (MPL-2.0), R bayesmeta (GPL ≥ 2), RBesT (GPL-3).
