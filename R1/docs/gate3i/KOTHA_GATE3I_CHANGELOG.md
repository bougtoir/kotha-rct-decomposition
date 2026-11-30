# KOTHA Gate 3I — changelog (JBS integration of the released software)

Base: Gate 3H (commit c3bfc7506, PR #854 branch). Work branch: devin/1795396430-kotha-s5l-licence (PR #861), which contains PR #854–#859 below it. No merge (D2).
Frozen and unchanged: engine `code/kotha_borrow.py` (SHA-256 7b7d07f4…a2e7ef), scientific ledger `results/numerical_ledger_R1.json` (869 entries, 291aca4a0d47deea), raw acquisition files (258/258 ledger rows match in fresh clones with autocrlf true and false; 10 rows refer to files not stored in git, as in S4), scientific figures and tables.

| Document | Change |
|---|---|
| Manuscript §1 | New paragraph: the work that the protocol's judgements require, and the software that implements it (Sections 2.9, 3.7); statistical properties are those of the methods used |
| Manuscript §2.8 | Pointer to the software (version from the DataCite record) |
| Manuscript §2.9 (new) | Implementation: shared engine, Pyodide web app, Python API/CLI, job file and local round trip with recompute-verified import, aggregate data only, human-judgement inputs stored separately from diagnostics, exploratory label, RCT-only first, audit record. Validation design (references, tolerances, cases) and burden protocol (task, 15 outputs, four workflows, counted quantities; one validator, no human participants) |
| Manuscript §3.7 (new) | Numerical comparisons 4,477 / 13 outside tolerance, by reference; τ = 2 truncation explanation for the adaptive-quadrature rows only; candidate-vs-release engine identity; verification limit (Stage C edit needs the original job); network/storage result with scope; burden counts 19/58/0/0 lines, 3/15/15/15 outputs, 70/85/123/123 fields, setup steps; not like-for-like vs existing packages; platform limits |
| Manuscript §4.3 | "whether it reduces the work of analysts has not been measured" replaced by the measured engineering result plus the statement that analyst time, effort and errors were not measured |
| Manuscript §4.5 | Third development (browser interface) now released (Sections 2.9 and 3.7), not evaluated with users |
| Data availability | Software availability sentence: version, licence scope, GitHub, PyPI, web app, version DOI and concept DOI |
| References | + Onishi 2026 (software, DataCite record), + Röver 2020 (bayesmeta, Crossref + JSS page range); 53 references, 53 DOIs |
| Abstract | Unchanged (249 words; the 250-word limit of the stored JBS instructions would be exceeded by a software sentence) |
| Response, AE-1 complexity paragraph | Software and measured burden added; concern explicitly kept open |
| Cover letter | Third direction now released, value of the public implementation stated, limits stated |
| Build | `code/software_ledger_R1.py` writes `results/software_evaluation_ledger_R1.json` (39 entries) from persisted evidence; `code/build_ms_R1.py` reads it (key-collision check) and supports DataCite software references; `code/citation_metadata_R1.py` resolves DataCite records |

Word count (main text): 7,839 (Gate 3H) → 8,836. Rendered text diff: `KOTHA_GATE3I_RENDERED_TEXT_DIFF_vs_GATE3H.diff`.
