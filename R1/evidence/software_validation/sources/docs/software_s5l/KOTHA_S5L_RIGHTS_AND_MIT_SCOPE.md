# KOTHA S5-L — Rights, code provenance and MIT scope (approval-card item A)

Not legal advice. Devin cannot determine legal ownership; this file records what the repository shows and lists what
only the author can attest. **Recommendation for A: ELIGIBLE FOR AUTHOR ATTESTATION** (no repository evidence of
third-party KOTHA-original code or of an outside rights holder; ownership itself remains unattested until the author
answers §4). Card A stays **pending** until then.

## 1. Licence text checks (S5-L staged tree `b1659165`)

| Check | Result |
|---|---|
| `LICENSE` is the standard MIT text | YES (SPDX MIT wording; SHA-256 prefix `f52f34b3…`) |
| Copyright line | `Copyright (c) 2026 Tatsuki Onishi` (exact) |
| `kotha_pkg/LICENSE` identical to root `LICENSE` | YES (`cmp` identical) |
| Wheel and sdist ship that `LICENSE`; `pyproject.toml` declares MIT | YES |
| `CITATION.cff` | author Onishi, Tatsuki; `license: MIT` |
| Web footer | “KOTHA code: MIT licence. Third-party runtime notices: third_party/NOTICES.md” |

## 2. Code provenance (what is KOTHA-original, what is not)

| Part | Origin found in repository | MIT applies? |
|---|---|---|
| Frozen engine `code/kotha_borrow.py` = `kotha_pkg/src/kotha/_engine/kotha_borrow.py` (SHA-256 `7b7d07f4…`) | Written in this project (R1 Gate 2A); implements published methods (power prior, robust MAP, normal–normal random effects). Methods are ideas, not copied code. No copyright headers, SPDX tags or “adapted from” markers found | YES (KOTHA-original) |
| `kotha` package modules (`analysis`, `cli`, `contract`, `csvio`, `report`, `texts`, `validate`, `verify`, `webapi`, `schemas`) | Written in this project (S2–S5) | YES |
| Web app source (`index.html`, `app.js`, `worker.js`, `app.css`, `report_frame.html`) | Written in this project; no vendored JS/CSS library | YES |
| Build/release scripts, tests, docs, examples | Written in this project | YES |
| Pyodide runtime, CPython stdlib, NumPy, SciPy, OpenBLAS and everything they contain | Third-party, redistributed unmodified in the web build only | **NO** — own licences (`webapp/third_party/NOTICES.md`) |
| Runtime dependencies NumPy/SciPy for the Python package | Not bundled; installed by the user from PyPI | NO (not distributed by KOTHA) |
| Test-only R packages (bayesmeta, RBesT), Playwright, axe-core | Not redistributed | NO |
| Data under `data/` (published trial summary statistics) | Aggregate values from published papers; citations in R1 ledger | MIT covers KOTHA's compilation/code only; no claim over the underlying published facts |

Searches run: copyright/SPDX/“adapted from”/“taken from”/“based on code”/Stack Overflow markers in `kotha_pkg/src`,
`webapp/src`, `code/kotha_borrow.py` — none (one false positive in an explanatory string in `verify.py`).

## 3. Repository metadata relevant to ownership (facts only)

- All 59 commits touching `rct-decomposition/R1` are authored and committed by the Devin bot
  (`devin-ai-integration[bot]`) and each carries `Co-Authored-By: Tatsuki Onishi <bougtoir@gmail.com>`.
  No other human contributor, external patch, or pull request from a third party appears.
- Manuscript title page: “Funding: No funding was received for this work.”; “no competing interests”;
  affiliation `[AUTHOR TO CONFIRM BEFORE SUBMISSION]` — so employer/university status is **not** established by
  the repository.
- No contributor licence agreement, institutional agreement, funder terms or commissioning contract is present
  (none expected in a repository; their absence proves nothing).
- The code was produced with an AI coding agent under the author's direction. Whether and how that affects
  copyrightability or ownership depends on jurisdiction and the AI service terms; Devin does not opine on it.

## 4. Author-only attestation checklist (answer privately; no contracts need to be uploaded)

Answer each YES/NO. Card A can be answered YES only if 1–7 support it; any “unsure” → keep A pending / seek rights review.

1. **Employment:** Was KOTHA created outside the scope of any employment, or does your employer's IP policy leave
   the rights with you (or has the employer agreed in writing to MIT release)?
2. **University / hospital / institution:** Does any institutional IP or software policy claim software written by
   you (including with institutional time, equipment or accounts)? If so, is MIT release permitted?
3. **Commissioned work:** Was any part written for, or paid by, a client or another party?
4. **Funding:** Confirm “no funding” also holds for the software; if any grant applies, do its terms allow MIT?
5. **Contributors:** Apart from you (and the AI agent acting on your instructions), did anyone else write or send
   code, text or data now in the tree?
6. **Permissions / copied material:** Did you add any code, figures or text from others into the KOTHA-original
   files? (Repository search found none.)
7. **AI-tool terms:** Have you checked that the terms of the AI services used allow you to license the output under MIT?
8. **Copyright line:** Is `Copyright (c) 2026 Tatsuki Onishi` the exact holder name and year you want?

## 5. MIT scope statement (for README/approval)

MIT applies only to KOTHA-original code listed as “YES” in §2. It does not apply to, and does not relicense,
Pyodide (MPL-2.0), CPython (PSF-2.0), NumPy, SciPy, OpenBLAS, reference LAPACK, libf2c or any other third-party file.
