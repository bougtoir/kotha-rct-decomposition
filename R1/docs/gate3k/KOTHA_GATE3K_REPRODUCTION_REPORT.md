# KOTHA Gate 3K-C — reproduction from the public mirror

Logs: `docs/gate3k/reproduction/` (local paths masked).

## A. Anonymous clone of tag `r1-reproduction-v2` (saved simulation outputs)
- `git clone --branch r1-reproduction-v2 https://github.com/bougtoir/kotha-rct-decomposition` with no stored credentials or git configuration → commit `8a681df3d911`, tree `9a1a544c`.
- Fresh Python 3.10.12 venv, `pip install -r R1/requirements_R1.txt` only (`pub_v2_pipfreeze.txt`). No access to the private repository or to unpublished files.
- `data/raw`: `sha256sum -c --ignore-missing SHA256SUMS SHA256SUMS_GATE2B` OK. Evidence `SHA256SUMS` OK.
- `KOTHA_SKIP_LONG=1 bash run_public_R1.sh` → exit 0; evidence `CHECK PASS`; pytest 6 passed.
- Comparison with the untouched clone (`pub_v2_compare.txt`): 1,308 files byte-identical; 23 differ only in embedded dates (16 PDF CreationDate, 6 DOCX `docProps/core.xml`, 1 PPTX zip timestamps) — semantic identity. Engine `7b7d07f4…` (also the package copy), numerical ledger `291aca4a…` (869 entries), software ledger `a716c07d…` reproduced byte for byte; all CSV, JSON, PNG and table files byte-identical.

## B. Full recomputation including the long simulations
- Clean copy of the audited export (sync-branch commit 1fcd9e89; analysis code, data and results identical to v2 — only `build_ms_R1.py` (tag name) and `public_evidence_R1.py` differ), separate venv with the same pinned versions, `bash run_public_R1.sh` without `KOTHA_SKIP_LONG`: main simulation (1,000 replicates), post hoc common-effect comparator and Stage C simulation re-run; exit 0.
- Raw simulation outputs: decompressed CSVs identical (528,001, 66,001 and 504,001 lines); the .gz files differ only in the gzip header timestamp (`long_simulation_raw_comparison.txt`). All summaries, tables, figures (PNG), ledgers byte-identical; PDFs/DOCX/PPTX semantically identical as in A (`g3k_full_compare.txt`). Log files differ only in timing lines and a pandas FutureWarning path.

## Not run / not reproducible from the mirror
- `build_data_R1.py`, `source_ledger_R1.py` (need PubMed abstract text, not redistributed), `citation_metadata_R1.py` (live Crossref queries; saved records used), `acquisition_gate2b_R1.py` (hashes excluded raw files). Their saved outputs are in the mirror.
- Historical Gate 3F ledger rewrite steps were not executed. No frozen scientific value changed.
- Software release (bougtoir/kotha v0.2.0rc1) was reproduced in S5-P (wheel rebuilt byte for byte by the Pages workflow; PyPI/TestPyPI hashes equal); not repeated here.
