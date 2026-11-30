# Public mirror note (R1)

This directory is the public copy of the R1 revision, exported by `code/public_mirror_export_R1.py` from the author's working repository (file list and SHA-256 in `PUBLIC_MIRROR_MANIFEST.csv`). The following are not redistributed:

- `data/raw/pubmed/pmid_*.txt`: PubMed abstract texts used to verify input values (copyright). Each is identified by its PMID in `data/raw/ACQUISITION_LEDGER.csv` and `data/SOURCE_VERIFICATION_LEDGER_R1B.csv` and can be re-downloaded from NCBI E-utilities (efetch, db=pubmed, rettype=abstract).
- `data/raw/journal/`: snapshots of publisher and journal web pages (author instructions, AI policy).
- Full-text articles used for verification (listed with SHA-256 in `data/raw/FULLTEXT_PRIVATE_MANIFEST.csv`; not distributed in any form).
- The working-repository folders `docs/software_s*/` and `data/raw/software_s*/`: they are distributed as a copy under `evidence/software_validation/sources/`, with local machine paths masked in 31 text files (see `evidence/software_validation/README.md` and `MANIFEST.csv`).

Because of these exclusions, `sha256sum -c` in `data/raw` reports the excluded files as missing; all other entries verify. The analysis inputs (`data/*.csv`), the magnesium dataset (CRAN metadat 1.6-0), Crossref and DataCite records, all results and the manuscript build do not depend on the excluded files, except `code/build_data_R1.py` and `code/source_ledger_R1.py`, which re-read the abstracts, and `code/public_evidence_R1.py`, which in this mirror runs in check mode against the shipped evidence copy.

The software itself is released separately: https://github.com/bougtoir/kotha (tag v0.2.0rc1), https://pypi.org/project/kotha/0.2.0rc1/, https://doi.org/10.5281/zenodo.24459449.
