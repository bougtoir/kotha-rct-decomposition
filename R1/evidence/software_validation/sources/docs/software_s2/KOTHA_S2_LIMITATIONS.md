# KOTHA S2 — Limitations (software)

These apply in addition to the scientific limitations in the manuscript (Stage C prespecified threshold not met, 0.4895 < 0.5; no net decision benefit over robust MAP; AE-1 not resolved).

## What the software is

- A decision and reporting workflow around existing methods (random-effects synthesis, power priors, robust MAP). It is not a new Bayesian estimator and is not shown to be better than robust MAP with the same screening.
- Aggregate data only. No patient-level data.
- Stage C is a human judgement typed in by the user. The software records it; it does not assess design credibility and cannot detect a wrong judgement.
- Compatibility (conflict) statistics cannot show that external data are transportable or that estimands match.
- When the treatment effect truly differs in a population excluded from the RCT, neither path can identify that effect from RCT and observational aggregates.
- Hash equality shows that a result belongs to a given job and was not altered after computation. It does not show the numbers are correct, the inputs are true, or the analysis is valid.

## Not done in S2

- S3 independent validation (this QC was run by the implementer).
- Browsers other than desktop Chrome 156 on Linux; any mobile device; Windows or macOS for either path.
- Network transfer size of the worker downloads; behaviour on GitHub Pages; offline use after caching.
- Manual accessibility review (screen reader, zoom, contrast). Automated axe-core only.
- Usability study or time-on-task; no claim of reduced burden.
- Direct Pyodide vs R1 empirical-output comparison (derived bound only).
- Line-by-line audit of notices bundled in the NumPy/SciPy wheels; resolution of Pyodide MPL-2.0 vs Apache-2.0 declaration.
- Installation from sdist; CPython other than 3.10.

## Design limits in schema 1.0

- Only the validated default settings (HalfNormal(0.5) tau prior, 401-point grid, vague N(0, 10²), fixed robust-MAP weights and alpha grid). Other settings are rejected rather than silently allowed.
- One effect measure (HR, OR or RR) and one target estimand per analysis; at most 50 rows recommended.
- Ratio effects on the log scale only; no continuous or difference measures.
- Tipping alpha searched on a 0.01 grid only.
- Schema readers accept exactly version 1.0.
- First load takes about 12 s and downloads about 79 MB uncompressed on the test machine; slow networks may need the local runner.
- The asset manifest detects corrupted or mismatched files, not a compromised host.

## Not authorised

No GitHub Pages deployment, PyPI/TestPyPI upload, Zenodo release, public repository, licence choice, JBS text change or journal submission has been made.
