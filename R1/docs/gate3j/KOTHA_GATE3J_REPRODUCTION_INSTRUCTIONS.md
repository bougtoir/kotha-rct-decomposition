# Reproducing the KOTHA JBS R1 results

Software (public): `pip install --pre kotha==0.2.0rc1`, or https://bougtoir.github.io/kotha/ ; source https://github.com/bougtoir/kotha (tag v0.2.0rc1; DOI 10.5281/zenodo.24459449). `kotha run <job.json> --output result.json --report report.html`; `kotha verify result.json --job job.json`. Example jobs: `kotha_pkg/examples/`.

Article (research tree `rct-decomposition/R1`; public mirror pending sync, see checklist item 3):
1. Python 3.10 with NumPy, SciPy, pandas, matplotlib, python-docx, python-pptx, pypandoc (pandoc), pytest.
2. `bash run_all_R1.sh` regenerates data, results (two long simulations: ~15 and ~25 min, plus the Stage C simulation), the scientific ledger (must equal SHA-256 291aca4a…), the software ledger, figures, DOCX/PPTX and audits.
3. Quick check without the long simulations: run the steps of `run_all_R1.sh` except `simulation_R1.py`, `sim_posthoc_ce_R1.py` and `sim_stagec_R1.py`; the ledger, figures and rendered documents are byte-identical to the committed ones (Gate 3J §3).
4. Raw inputs: `data/raw/**/ACQUISITION_LEDGER*.csv` (URL, UTC time, size, SHA-256, terms); copyrighted full texts are not redistributed.
