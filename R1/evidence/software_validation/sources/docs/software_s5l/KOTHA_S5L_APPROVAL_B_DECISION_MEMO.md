# KOTHA S5-L — Decision memo for approval-card item B (Devin recommendation, not author approval)

Not legal advice. This memo is a recommendation. **It is not the author's ACCEPT/HOLD answer to card B, and it
approves nothing on cards A–H.**

## Recommendation

| Candidate | Recommendation for B |
|---|---|
| S5 candidate `e1f6dfc9` (wheel `af533b03…`, sdist `398aad5a…`) | **HOLD** — its `NOTICES.md` lacked notices for components compiled into the redistributed NumPy, SciPy and OpenBLAS binaries (bundled NumPy/SciPy components, reference LAPACK, libf2c) and pointed to a path outside the distribution |
| S5-L candidate `b1659165` (export of `bougtoir/wip` `4a22e010`) | **ACCEPT WITH DOCUMENTED RESIDUALS** |

## Why the S5-L candidate is acceptable with residuals

1. **Pyodide licence:** repository `LICENSE` at the exact 0.26.4 commit is MPL-2.0; maintainers later corrected the
   wrong `package.json` value to MPL-2.0 (PR #5680). Treating the runtime as MPL-2.0 is defensible and the stricter
   choice. MPL-2.0 §3.2 duties are met: unmodified files, licence text shipped, exact Source Code Form URL given.
2. **Missing notices found in S5-L were added**, verbatim from pinned upstream sources, and are reachable from the
   web build footer and in the source tree (`webapp/third_party/`, 21 files).
3. **Regression protection:** `webapp/tests/test_notices.py` (4 tests) fails if a named notice is missing, a shipped
   notice is unlisted, the MPL source pointer disappears, or an internal path returns; it runs in the public CI.
4. No shipped third-party component in the targeted list remains **UNVERIFIED**; no identified missing obligation remains.

## Residuals that the author accepts by answering B = ACCEPT

| ID | Residual | Status |
|---|---|---|
| R-B1 | npm metadata for `pyodide@0.26.4` still says Apache-2.0; the fix is not retroactive | documented in `NOTICES.md` and S5-L evidence |
| R-B2 | libf2c notice from secondary sources (netlib.org timed out); four sources byte-identical | PARTIALLY VERIFIED; re-fetch from netlib before Pages if possible |
| R-B3 | SciPy f2c-translated Fortran components that SciPy itself does not list (e.g. MINPACK, QUADPACK, ODEPACK) not independently re-derived | PARTIALLY VERIFIED; follows upstream SciPy notice practice |
| R-B4 | Audit is targeted, not symbol-level, not a full SBOM | stated in `NOTICES.md` |
| R-B5 | bzip2 version and LLVM sub-runtime coverage inferred from Emscripten 3.1.58 port definitions | PARTIALLY VERIFIED |

## Consequences of choosing S5-L remediation

- Approval-card values for C/F1/F2/G1 that cite `e1f6dfc9`, wheel `af533b03…` and sdist `398aad5a…` are
  **invalidated**. New values: staged tree `b1659165b6ba2ecb1dae0fe41c5ddca069724188`; wheel
  `ce09d577…0cd8`; sdist `be2efa53…55d6`. The author must re-approve against the new values.
- Engine, 869-entry ledger, scientific conclusions, Stage C criterion (0.4895 < 0.5) and the 13 retained reference
  FAILs are unchanged.

## If the author answers B = HOLD

Do not deploy the web build (card E) and do not publish any artifact containing the Pyodide runtime. The Python
package alone (no third-party code) is unaffected by B, but still requires A and F answers.
