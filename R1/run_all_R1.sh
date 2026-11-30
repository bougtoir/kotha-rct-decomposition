#!/usr/bin/env bash
# Regenerate every R1 (Gate 2A) result, table and figure from persisted raw data.
set -euo pipefail
cd "$(dirname "$0")"
python3 code/build_data_R1.py
python3 code/empirical_R1.py > results/empirical_log_R1.txt
python3 code/design_illustration_R1.py > results/design_illustration_log_R1.txt
python3 code/simulation_R1.py --reps 1000 > results/simulation_log_R1.txt   # ~15 min, 66 scenarios
python3 code/tables_R1.py
python3 code/sim_summary_R1.py > results/sim_summary_log_R1.txt
# Gate 2B (post hoc / audit; not part of the confirmatory protocol)
python3 code/sim_posthoc_ce_R1.py > results/sim_posthoc_ce_log_R1.txt   # ~25 min, same data sets
python3 code/scale_audit_R1.py
python3 code/source_ledger_R1.py
python3 code/citation_metadata_R1.py
python3 code/acquisition_gate2b_R1.py
# Gate 3 (Stage C validation, constructive example, design example, Mozaffarian sensitivity, source categories)
python3 code/sim_stagec_R1.py                     # long run; writes results/stagec_raw_R1.csv.gz and stagec_scenarios_R1.csv
python3 code/stagec_summary_R1.py
python3 code/two_worlds_R1.py
python3 code/design_prospective_R1.py
python3 code/mozaffarian_sensitivity_R1.py
python3 code/gate3g_source_ledger_R1.py
python3 code/numerical_ledger_R1.py
# Gate 3I software evaluation ledger (separate from the scientific ledger; reads persisted S3-R/S5 evidence)
python3 code/software_ledger_R1.py
# Gate 2B manuscript build (all numbers from results/numerical_ledger_R1.json)
python3 code/figures_ms_R1.py
python3 code/build_ms_R1.py
python3 code/pptx_R1.py
python3 code/audit_ms_R1.py > /dev/null
python3 code/audit_docs_R1.py
python3 code/figures_R1.py
python3 code/figures_R1.py --sim
python3 -m pytest -q tests
(cd data/raw && sha256sum -c SHA256SUMS && sha256sum -c SHA256SUMS_GATE2B)
