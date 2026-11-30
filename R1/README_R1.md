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

**Reproduce from the public mirror (`bougtoir/kotha-rct-decomposition`, tag `r1-reproduction-v3`):**

```
cd R1
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements_R1.txt
bash run_public_R1.sh                     # full: includes the 1,000-replicate simulations (several hours)
KOTHA_SKIP_LONG=1 bash run_public_R1.sh   # reuses the saved simulation outputs in results/
```

- `run_public_R1.sh` skips the steps that read material not redistributed in the mirror (PubMed abstract text `data/raw/pubmed/pmid_*.txt`, publisher pages, private full texts) or that query live web services: `build_data_R1.py`, `source_ledger_R1.py`, `citation_metadata_R1.py`, `acquisition_gate2b_R1.py`. Their saved outputs (`data/*.csv`, ledgers, Crossref records) are included. It also omits the historical Gate 3F ledger-rewrite steps.
- Raw data integrity in the mirror: `cd data/raw && sha256sum -c --ignore-missing SHA256SUMS && sha256sum -c --ignore-missing SHA256SUMS_GATE2B` (the excluded files are listed in `PUBLIC_MIRROR_NOTE.md` and `PUBLIC_MIRROR_REMOVED.txt`).
- Tag `r1-reproduction-v1` (commit `b367f8f`) has the same analysis content but its README still pointed to `run_all_R1.sh`, which needs files not redistributed in the mirror; `r1-reproduction-v2` (commit `8a681df`) adds these public instructions, `requirements_R1.txt` and the provenance and claim–evidence sections of `evidence/software_validation/README.md`; `r1-reproduction-v3` adds the Gate 3K reproduction and QC records (`docs/gate3k/`) and one wording correction in the response to reviewers. The analysis code, data and results are identical in v1–v3.
- Software validation evidence: `evidence/software_validation/` (`cd evidence/software_validation && sha256sum -c SHA256SUMS`).

**Reproduce everything (author's full working tree only):** `bash run_all_R1.sh` (Python ≥ 3.10, numpy, scipy, pandas, matplotlib, tabulate, pytest; manuscript build additionally python-docx, python-pptx, pypandoc_binary).
- The simulation seeds are fixed (20261122 + scenario index).
- Raw data integrity: `cd data/raw && sha256sum -c SHA256SUMS && sha256sum -c SHA256SUMS_GATE2B`.
