# KOTHA S5 — Adversarial review of the staged public tree and artefacts

Reviewer stance: a hostile reviewer, licence auditor and security reviewer looking for reasons not to publish.

| # | Attack / question | Finding | Class |
|---|---|---|---|
| 1 | Does any file claim more than the evidence? | README, `.zenodo.json`, release notes state research use only, no net advantage over robust MAP, Stage C criterion failed (0.4895 < 0.5), Stage C not machine-verified, no usability study. No "validated", "outperforms", "accessible", "secure" claims. | OK |
| 2 | Platform claims | Linux tested; Windows Server 2022 only for 0.1.0; Windows 11 and macOS stated as untested. | NONBLOCKER WITH LIMITATIONS |
| 3 | Can a forged result be shown as verified? | F0–F9 rejected in 8 Python envs and 6 browser profiles. F10 (edited Stage C + self-consistent recomputation) passes without the original job; shown with explicit wording. Hashes do not prove authorship or provenance. | NONBLOCKER WITH LIMITATIONS |
| 4 | Hidden numerical disagreement | 13 FAIL rows vs bayesmeta/RBesT/Hquad retained and explained; none involves R1 article values (web vs R1 1,320/1,320). | NONBLOCKER WITH LIMITATIONS |
| 5 | Leaked private files / credentials / patient data | None found in tree, wheel, sdist, web build. Research working files excluded and listed in `docs/PROVENANCE.md`. | OK |
| 6 | Licence gaps in redistributed runtime | All identified components have notices; Pyodide metadata says Apache-2.0 (upstream fixed to MPL-2.0); WASM check targeted, not symbol-level. | NONBLOCKER WITH LIMITATIONS (card B) |
| 7 | Copyright owner | "Tatsuki Onishi" from repository metadata; institutional rights unknown to Devin. | Author confirmation (card A) |
| 8 | Network leaks | Same-origin only by code, CSP and browser logs; Pages host logs requests (documented). | OK |
| 9 | Accidental publication by CI | Pages and PyPI workflows are `workflow_dispatch` only; PyPI needs GitHub environment approval and trusted-publisher setup; Tests workflow has `contents: read`. | OK |
| 10 | Reproducibility of artefacts | Wheel and web build byte-reproducible with SOURCE_DATE_EPOCH; sdist reproducible in content but not in archive bytes. | NONBLOCKER WITH LIMITATIONS |
| 11 | Provenance/identity | Staged commit is authored by the Devin bot identity; if the author re-commits under their own identity, the source commit changes and the artefacts must be rebuilt and rechecked (runbook). | Author decision (card C) |
| 12 | Metadata pointing to things that do not exist | `CITATION.cff` `repository-code` and README links point to `https://github.com/bougtoir/kotha`, which does not exist until card C. No DOI written. | NONBLOCKER (valid only if C = YES) |
| 13 | Test harness reliability | Smoke harness check for unsafe HTML was stale (S3-R moved report rendering); corrected in the harness, app unchanged, 46/46 PASS. | OK (documented deviation) |
| 14 | Monorepo residue | `.gitignore` includes a few monorepo-only patterns; harmless. | NONBLOCKER |
| 15 | Usability claims from burden numbers | 0 vs 58 authored code lines is an engineering measure; KOTHA needs 123 input fields vs 85 manual / 70 basic Bayesian. No human-burden claim. | OK |

Blocker triage: **BLOCKER: none.** NONBLOCKER WITH LIMITATIONS: rows 2, 3, 4, 6, 10, 12, 14. UNTESTED: Windows 11, macOS,
native Windows for 0.2.0rc1, real mobile devices, screen reader, native zoom, OS high contrast, human usability, live GitHub
Pages/PyPI/Zenodo behaviour.
