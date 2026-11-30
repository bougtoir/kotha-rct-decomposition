"""S3 validator-chosen synthetic cases (N1-N7). All values are synthetic and labelled as such."""
import json, os, copy
HERE = os.path.dirname(os.path.abspath(__file__))
SYN = dict(population="synthetic", treatment_contrast="synthetic treatment vs control", outcome="synthetic outcome",
           follow_up="synthetic", estimand_type="ITT", source_doi="not applicable (synthetic)",
           source_locator="R1/kotha_pkg/tools/s3_independent/make_cases.py", verification_level="synthetic")

def row(label, role, meas, est, lo=None, hi=None, level=None, se=None):
    r = dict(label=label, role=role, effect_measure=meas, estimate=est, ci_lower=lo, ci_upper=hi,
             ci_level=level, se_log=se); r.update(SYN); return r

def job(cid, title, meas, rows, stage_c=None, mcid=0.85):
    j = {"schema": "kotha-job", "schema_version": "1.0", "analysis_id": cid, "title": title,
         "target_estimand": {"population": "synthetic", "treatment_contrast": "synthetic treatment vs control",
                             "outcome": "synthetic outcome", "follow_up": "synthetic", "effect_measure": meas,
                             "estimand_type": "ITT"},
         "clinically_relevant_ratio": mcid, "estimates": rows}
    if stage_c is not None: j["stage_c"] = stage_c
    return j

CRED = {"judgement": "credible", "reasons": {k: "synthetic validation reason" for k in
        ("confounding", "treatment_definition", "outcome", "population", "negative_controls")},
        "uncertainty": "synthetic", "assessor": "S3 validator (synthetic case)", "date": "2026-11-22"}
CASES = {
 "N1_or": job("s3-n1-or", "S3 N1: odds ratios, k_R=3, k_E=4", "OR", [
    row("RCT a", "rct", "OR", 0.80, 0.62, 1.03, 0.95), row("RCT b", "rct", "OR", 0.92, 0.70, 1.21, 0.95),
    row("RCT c", "rct", "OR", 0.70, 0.45, 1.09, 0.95),
    row("Ext a", "external", "OR", 0.65, 0.55, 0.77, 0.95), row("Ext b", "external", "OR", 0.72, 0.60, 0.86, 0.95),
    row("Ext c", "external", "OR", 0.60, 0.45, 0.80, 0.95), row("Ext d", "external", "OR", 0.85, 0.70, 1.03, 0.95)], CRED),
 "N2_rr_kE1": job("s3-n2-rr", "S3 N2: risk ratios, single external source", "RR", [
    row("RCT a", "rct", "RR", 0.90, 0.75, 1.08, 0.95), row("RCT b", "rct", "RR", 0.95, 0.80, 1.13, 0.95),
    row("Ext a", "external", "RR", 0.70, 0.60, 0.82, 0.95)]),
 "N3_wide": job("s3-n3-wide", "S3 N3: very wide CIs", "HR", [
    row("RCT a", "rct", "HR", 0.8, 0.2, 3.2, 0.95), row("RCT b", "rct", "HR", 1.2, 0.3, 4.8, 0.95),
    row("Ext a", "external", "HR", 0.5, 0.1, 2.5, 0.95), row("Ext b", "external", "HR", 0.9, 0.2, 5.0, 0.95)]),
 "N4_kR1_conflict": job("s3-n4-conflict", "S3 N4: single RCT, strong external conflict", "HR", [
    row("RCT a", "rct", "HR", 1.00, se=0.08),
    row("Ext a", "external", "HR", 0.50, se=0.05), row("Ext b", "external", "HR", 0.55, se=0.06)],
    {"judgement": "not_credible", "reasons": {"confounding": "synthetic: external sources assumed confounded"}, "uncertainty": "low", "assessor": "S3 validator", "date": "2026-11-22"}),
 "N5_extreme": job("s3-n5-extreme", "S3 N5: extreme ratios, mixed precision", "HR", [
    row("RCT a", "rct", "HR", 0.05, se=1.2), row("RCT b", "rct", "HR", 20.0, se=1.5), row("RCT c", "rct", "HR", 0.9, se=0.1),
    row("Ext a", "external", "HR", 0.3, se=0.2), row("Ext b", "external", "HR", 15.0, se=2.0)]),
 "N6_mixed_levels": job("s3-n6-mixed", "S3 N6: SE rows mixed with 90% and 99% CI rows", "HR", [
    row("RCT a", "rct", "HR", 0.85, se=0.1), row("RCT b", "rct", "HR", 0.88, 0.75, 1.03, 0.90),
    row("Ext a", "external", "HR", 0.78, 0.70, 0.87, 0.99), row("Ext b", "external", "HR", 0.80, se=0.07)],
    {"judgement": "uncertain", "reasons": {"confounding": "unclear"}, "uncertainty": "high", "assessor": "S3 validator", "date": "2026-11-22"}),
 "N7_null_no_tip": job("s3-n7-null", "S3 N7: near-null, tipping alpha not reached", "HR", [
    row("RCT a", "rct", "HR", 1.02, se=0.05), row("RCT b", "rct", "HR", 0.99, se=0.06),
    row("Ext a", "external", "HR", 1.01, se=0.04), row("Ext b", "external", "HR", 0.98, se=0.05)], mcid=0.9),
}
if __name__ == "__main__":
    for k, j in CASES.items():
        json.dump(j, open(os.path.join(HERE, "cases", k + "_job.json"), "w"), indent=1)
    print(len(CASES), "cases written")
