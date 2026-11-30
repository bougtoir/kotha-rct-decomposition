# KOTHA S1 — Two-week execution plan

| Stage | Dates (2026) | Output | Exit criterion |
|---|---|---|---|
| S1 | 22–23 Nov | This package | Author approves scope and architecture |
| S2 implementation | 24 Nov–1 Dec | Static app (separate private branch/repo), Pyodide engine, validator, Stage C form, export, CI | All Tier B features built; unit and oracle tests run in CI |
| S3 validation | 2–4 Dec | Validation report (numerical, negative, operational, browsers) | Section 2 tolerances met; failures documented |
| Gate 3I | 5–6 Dec | Manuscript/response/cover letter integration (only S3-validated statements) | Author approves text |
| Gate 3J | 7 Dec | Final QC | Ledger, citations, formatting, pronoun checks |
| Resubmission | from 8 Dec | Author-controlled upload | Author decision |

Critical path: Pyodide self-hosting and CI (S2 days 1–3) → validator and export (days 4–6) → S3. Slack: ~1 day.

## Fallback
- If S2/S3 slip: resubmit JBS without the app; the manuscript stays self-sufficient and the app remains "future development" (current Gate 3H text).
- If Pyodide performance fails: reduced-scope mode (pre-computed examples + Python engine), described as such.

## Author decisions
1. Approve READY FOR S2 WITH REDUCED SCOPE and the Pyodide architecture.
2. Licence for KOTHA code (e.g., MIT or GPL-3) and the public repository name (topic-only, no journal name).
3. Whether the app is mentioned in the JBS resubmission at all, or only after S3.
4. Whether Software Impacts is pursued (eligibility and APC must be verified by the author; the journal pages returned HTTP 403 in S1).
5. Whether a small user study is wanted (needed for any usability claim; outside this schedule).
