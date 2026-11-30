# KOTHA S5-L — Primary licence evidence (Pyodide 0.26.4 discrepancy and bundled runtime notices)

Scope: evidence-gathering and decision support for approval-card item B. **Not legal advice. Not release approval.**
All raw files are stored in `data/raw/software_s5l/` and listed with URL, UTC retrieval time, conditions, size,
SHA-256 and terms in `data/raw/software_s5l/ACQUISITION_LEDGER_S5L.csv` (83 rows; no row without a source URL).
Retrieval window: 2026-11-23T01:13:50Z–01:31Z (UTC).

## 1. Pyodide 0.26.4: the discrepancy, with primary sources

| # | Fact | Primary source (immutable where possible) | Local snapshot (SHA-256 prefix) |
|---|---|---|---|
| P1 | Tag `0.26.4` resolves to commit `0c40393deefbbf42243db0253d85b13a5f8d6206` | `https://api.github.com/repos/pyodide/pyodide/git/ref/tags/0.26.4` | `upstream/gh_pyodide_ref_tag_0.26.4.json` (`6867682f…`) |
| P2 | Repository `LICENSE` at that commit is **Mozilla Public License Version 2.0** (16,725 bytes) | `https://raw.githubusercontent.com/pyodide/pyodide/0c40393deefbbf42243db0253d85b13a5f8d6206/LICENSE` | `upstream/pyodide_0c40393deefb_LICENSE` (`1f256eca…`); identical text shipped as `webapp/third_party/pyodide_0.26.4_LICENSE` |
| P3 | `src/js/package.json` at that commit has `"license": "Apache-2.0"` | `…/0c40393deefbbf42243db0253d85b13a5f8d6206/src/js/package.json` | `upstream/pyodide_0c40393deefb_src_js_package.json` (`f7beafe7…`) |
| P4 | npm registry record `pyodide@0.26.4` has `"license":"Apache-2.0"` | `https://registry.npmjs.org/pyodide/0.26.4` | `upstream/npm_registry_pyodide_0.26.4.json` (`5a3043ce…`) |
| P5 | npm tarball `pyodide-0.26.4.tgz`, SHA-256 `04c2d423c77ec87025d2a61e7d82fe00355a8f24471d60e012da5b3731e32ea5`; contains **no LICENSE file** | `https://registry.npmjs.org/pyodide/-/pyodide-0.26.4.tgz` | `upstream/pyodide-0.26.4.npm.tgz` |
| P6 | The redistributed runtime files (`pyodide.js`, `pyodide.asm.js`, `pyodide.asm.wasm`, `python_stdlib.zip`, `pyodide-lock.json`) are byte-identical to the corresponding files in P5 | byte comparison (S5, re-confirmed S5-L: S5-L web build runtime files byte-identical to the S5 build) | — |
| P7 | Upstream commit `00c83747c89271cb67d9de0b1668950f10f50c51` changes only `src/js/package.json`: `"license": "Apache-2.0"` → `"license": "MPL-2.0"` | `https://github.com/pyodide/pyodide/commit/00c83747c89271cb67d9de0b1668950f10f50c51.patch` and API record | `upstream/pyodide_commit_00c83747.patch` (`f700016b…`), `upstream/gh_pyodide_commit_00c83747.json` |
| P8 | PR pyodide/pyodide#5680 “Fix package.json license field”, merged 2025-06-03T01:36:47Z, merge commit `00c83747…` | `https://github.com/pyodide/pyodide/pull/5680` (API record) | `upstream/gh_pyodide_pull_5680.json` (`8c242ee0…`) |
| P9 | `0c40393d…` (tag) and `00c83747…` are on diverged lines (`ahead_by` 575, `behind_by` 66): the fix is **not** part of 0.26.4 | GitHub compare API | `upstream/gh_compare_0.26.4_to_00c83747.json` |

## 2. Resolution (what the evidence supports, and what it does not)

1. **Supported:** the licence actually granted by the copyright holders for the Pyodide source tree at the 0.26.4 tag
   is MPL-2.0 (P2). The project maintainers later stated that the `package.json` value was wrong and changed it to
   MPL-2.0 (P7, P8). Treating the redistributed 0.26.4 runtime files as MPL-2.0 Executable Form is therefore the
   defensible, more conservative reading: MPL-2.0 imposes source-availability and notice duties that Apache-2.0 does
   not, so complying with MPL-2.0 does not under-comply relative to the metadata value.
2. **Not supported / not claimed:** the published 0.26.4 npm metadata was **not** retroactively corrected (P4, P9).
   Anyone inspecting npm will still see `Apache-2.0`. This remains a documented residual, not a resolved fact.
3. **What KOTHA does to meet MPL-2.0 for the Executable Form (section 3.2):** files are redistributed unmodified;
   the MPL-2.0 text ships next to them; `NOTICES.md` names the exact Source Code Form location
   (`https://github.com/pyodide/pyodide/tree/0c40393deefbbf42243db0253d85b13a5f8d6206`, including
   `packages/*/meta.yaml` and patches) and the hiwire source (`hoodmane/hiwire@49f3450e…`), and states that the
   KOTHA MIT licence does not apply to these files. KOTHA does not modify or combine MPL-covered source files, so no
   Larger-Work source disclosure for KOTHA code arises from MPL-2.0 (MPL is file-level).

## 3. Notices for components compiled into the redistributed binaries

S5 had checked Pyodide core components (CPython 3.12.1, Emscripten 3.1.58 runtime, Expat, HACL*, libffi, hiwire,
zlib 1.2.13, bzip2 1.0.6, musl, LLVM libc++/libc++abi/compiler-rt). S5-L extended the targeted check to the three
Pyodide packages KOTHA loads and found **missing notices** in the S5 candidate:

| Gap in S5 candidate `e1f6dfc9` | Evidence | S5-L remedy (commit `4a22e010`) |
|---|---|---|
| NumPy wheel compiles lapack-lite, random bit generators and other bundled code whose notices are only in the NumPy source `LICENSES_bundled.txt` and per-directory licence files; the Pyodide wheel carries only `LICENSE.txt` + 2 nested notices | NumPy 1.26.4 sdist (SHA-256 `2a02aba9…2010`), Pyodide `packages/numpy/meta.yaml` | `numpy_1.26.4_LICENSES_bundled.txt`, `numpy_1.26.4_bundled_component_licences.txt` (verbatim) |
| SciPy wheel compiles SuperLU, ARPACK, PROPACK, Qhull, HiGHS, UNU.RAN, Boost.Math, Cephes, etc.; only 4 nested notices in the wheel | SciPy 1.12.0 sdist (SHA-256 `4bf5abab…36a3`), `packages/scipy/meta.yaml` | `scipy_1.12.0_LICENSES_bundled.txt`, `scipy_1.12.0_bundled_component_licences.txt` (verbatim) |
| `libopenblas.so` includes reference LAPACK (`lapack-netlib`, own BSD-style licence); `openblas-0.3.26.zip` contains no notice at all | OpenBLAS v0.3.26 archive (SHA-256 `4e6e4f5c…2c68`) and raw `lapack-netlib/LICENSE` | `openblas_0.3.26_lapack-netlib_LICENSE` |
| Pyodide recipe links libf2c (CLAPACK 3.2.1 `F2CLIBS/libf2c`) into OpenBLAS; notice absent | `packages/openblas/meta.yaml`, `packages/libf2c/meta.yaml` at `0c40393d…` | `libf2c_clapack-3.2.1_Notice` |
| `NOTICES.md` pointed to an internal path (`data/raw/software_s4`) not present in the distribution | S5 `NOTICES.md` | replaced by public upstream URLs; test asserts no internal path |

Acquisition condition for libf2c: `netlib.org` (`clapack.tgz`, `f2c/libf2c.zip`) timed out on every attempt
(2026-11-23T01:18Z–01:31Z). The notice was taken from three independent public CLAPACK 3.2.1 mirrors
(NIRALUser, alphacep, openmeeg) and from `hoodmane/f2c` (the f2c fork used by Pyodide); all four are byte-identical
(SHA-256 prefix `44561c44…`). This is **secondary** evidence for the canonical netlib text.

## 4. Notice reachability

| Channel | Third-party binaries included? | Notices reachable |
|---|---|---|
| Static web build (`webapp/dist`, the Pages artifact) | yes (Pyodide runtime, NumPy, SciPy, OpenBLAS) | `third_party/` (21 files incl. `NOTICES.md`) copied by `build.py`; footer link “Third-party runtime notices: third_party/NOTICES.md” on `index.html` |
| Public source tree / offline ZIP or git bundle | no binaries (runtime is fetched/pinned at build time) | `webapp/third_party/` (same 21 files) |
| Wheel / sdist (`kotha` package) | no third-party code (runtime deps NumPy/SciPy are installed separately from PyPI) | MIT `LICENSE` only; nothing further required |

## 5. Limits

Targeted, non-exhaustive identification from build recipes, port definitions, version strings and upstream licence
files; **not** a symbol-level audit, not a full SBOM, and not legal advice. Notices for components that upstream
projects themselves do not list (e.g. some f2c-translated Fortran inside SciPy that SciPy treats as covered by its
own files) were not independently re-derived.
