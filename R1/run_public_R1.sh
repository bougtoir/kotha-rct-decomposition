#!/usr/bin/env bash
# Public-mirror reproduction of KOTHA R1 (Gate 3K). Same order as run_all_R1.sh, without the four steps that need
# files not redistributed in the mirror or network access: build_data_R1.py and source_ledger_R1.py (PubMed abstract
# texts), citation_metadata_R1.py (live Crossref queries; saved records are used instead) and acquisition_gate2b_R1.py
# (hashes the excluded raw files). The historical Gate 3F ledger script is not run. Set KOTHA_SKIP_LONG=1 to reuse the
# saved simulation outputs instead of re-running the three long simulations (~1-2 h in total).
set -euo pipefail
cd "$(dirname "$0")"
python3 code/empirical_R1.py > results/empirical_log_R1.txt
python3 code/design_illustration_R1.py > results/design_illustration_log_R1.txt
if [ -z "${KOTHA_SKIP_LONG:-}" ]; then python3 code/simulation_R1.py --reps 1000 > results/simulation_log_R1.txt; fi
python3 code/tables_R1.py
python3 code/sim_summary_R1.py > results/sim_summary_log_R1.txt
if [ -z "${KOTHA_SKIP_LONG:-}" ]; then python3 code/sim_posthoc_ce_R1.py > results/sim_posthoc_ce_log_R1.txt; fi
python3 code/scale_audit_R1.py
if [ -z "${KOTHA_SKIP_LONG:-}" ]; then python3 code/sim_stagec_R1.py; fi
python3 code/stagec_summary_R1.py
python3 code/two_worlds_R1.py
python3 code/design_prospective_R1.py
python3 code/mozaffarian_sensitivity_R1.py
python3 code/gate3g_source_ledger_R1.py
python3 code/numerical_ledger_R1.py
python3 code/software_ledger_R1.py
python3 code/public_evidence_R1.py
python3 code/figures_ms_R1.py
python3 code/build_ms_R1.py
python3 code/pptx_R1.py
python3 code/audit_ms_R1.py > /dev/null
python3 code/audit_docs_R1.py
python3 code/figures_R1.py
python3 code/figures_R1.py --sim
python3 -m pytest -q tests
