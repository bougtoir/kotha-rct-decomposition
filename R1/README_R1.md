# KOTHA R1 (JBS major revision) — Gate 2A scientific reconstruction

The original submission files in `rct-decomposition/` are unchanged. Everything for the revision lives in `R1/`.

| Path | Content |
|---|---|
| `data/raw/` | Persisted raw sources: PubMed abstracts, CRAN metadat 1.6-0 tarball. Includes `ACQUISITION_LEDGER.csv` (URL, retrieval date, bytes, SHA-256, licence) and `SHA256SUMS` |
| `data/*.csv` | Corrected analysis inputs, legacy-vs-verified comparisons and `SOURCE_VERIFICATION_LEDGER_R1.csv` |
| `code/kotha_borrow.py` | Common borrowing engine used by both the empirical analyses and the simulation. Methods: RCT-only, fixed-α PP, NPP, robust MAP, conflict tests, KOTHA gate, FE/DL |
| `code/build_data_R1.py` | raw → corrected inputs |
| `code/empirical_R1.py` | statin and magnesium re-analyses, OIS/TSA, tipping point |
| `code/simulation_R1.py` | prespecified ADEMP simulation (`docs/KOTHA_SIMULATION_PROTOCOL_R1.md`) |
| `code/design_illustration_R1.py` | illustrative prospective trial-design calculation |
| `code/tables_R1.py`, `code/figures_R1.py` | tables (`tables/`) and figures (`figures/`), generated from `results/` |
| `code/sim_posthoc_ce_R1.py` | **post hoc** common-effect RCT-only comparator on the same simulated data sets (Gate 2B, A-5) |
| `code/scale_audit_R1.py` | statin HR/RR/OR scale audit (RCT arms) |
| `code/source_ledger_R1.py` | study-level source-verification ledger `data/SOURCE_VERIFICATION_LEDGER_R1B.csv` |
| `code/citation_metadata_R1.py`, `code/acquisition_gate2b_R1.py` | Crossref DOI audit; Gate 2B raw-file ledger and `data/raw/SHA256SUMS_GATE2B` |
| `code/numerical_ledger_R1.py` | `results/numerical_ledger_R1.json`: every number used in the manuscript |
| `code/figures_ms_R1.py` | manuscript Figures 1–5 and S1–S4 (`manuscript/figures/`, PNG 300 dpi and vector PDF) |
| `code/build_ms_R1.py`, `code/supp_tables_R1.py` | builds manuscript, title page, main tables, supplement, response and cover letter (`manuscript/out/`) from `manuscript/src/*.md`, the numerical ledger and saved Crossref records; stops on any unresolved number or citation key |
| `code/pptx_R1.py` | editable figure deck `manuscript/out/KOTHA_JBS_R1_MAIN_FIGURES.pptx` |
| `code/audit_ms_R1.py`, `code/audit_docs_R1.py` | figure/table citation order, DOCX format, numerical and citation audits (`docs/gate2b/`) |
| `tests/` | engine regression tests |
| `docs/` | Gate 2A deliverables |

**Reproduce everything:** `bash run_all_R1.sh` (Python ≥ 3.10, numpy, scipy, pandas, matplotlib, tabulate, pytest; manuscript build additionally python-docx, python-pptx, pypandoc_binary).
- The simulation seeds are fixed (20261122 + scenario index).
- Raw data integrity: `cd data/raw && sha256sum -c SHA256SUMS && sha256sum -c SHA256SUMS_GATE2B`.
