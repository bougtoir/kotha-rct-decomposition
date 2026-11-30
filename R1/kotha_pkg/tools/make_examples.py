"""Build example jobs from the R1 source datasets (run inside the wip repository)."""
import copy
import json, os, sys
import numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); PKG = os.path.dirname(H); R1 = os.path.dirname(PKG)
sys.path.insert(0, os.path.join(R1, "code"))
from empirical_R1 import log_or
sys.path.insert(0, os.path.join(PKG, "src"))
from kotha.validate import DEFAULT_SETTINGS
D = os.path.join(R1, "data"); OUT = os.path.join(PKG, "examples")
DOI = {17984166: "10.1056/NEJMoa0706201", 18757089: "10.1016/S0140-6736(08)61240-4", 15110204: "10.1016/j.amjcard.2004.01.039",
       17077375: "10.1001/jama.296.17.2105", 16490817: "10.1161/CIRCULATIONAHA.105.591446", 16846656: "10.1016/j.ijcard.2006.03.057"}
VER = {"CORONA 2007": "full_text", "Mozaffarian 2004": "full_text"}
EST = {"CORONA 2007": "mITT", "GISSI-HF 2008": "ITT"}
NODEC = {"judgement": None, "reasons": {}, "uncertainty": None, "assessor": None, "date": None}


def base(aid, title, measure, pop, contrast, outcome, fu, et="ITT", crr=0.85):
    return {"schema": "kotha-job", "schema_version": "1.0", "analysis_id": aid, "title": title,
            "target_estimand": {"population": pop, "treatment_contrast": contrast, "outcome": outcome, "follow_up": fu,
                                "effect_measure": measure, "estimand_type": et},
            "clinically_relevant_ratio": crr, "estimates": [], "settings": copy.deepcopy(DEFAULT_SETTINGS), "stage_c": None}


def statins():
    j = base("statins-hf-r1", "Statins in chronic heart failure (R1 empirical case)", "HR", "adults with chronic heart failure",
             "statin vs placebo/no statin", "all-cause death", "approximately 1-4 years")
    st = pd.read_csv(os.path.join(D, "statins_rct_R1.csv")); ob = pd.read_csv(os.path.join(D, "statins_obs_R1.csv"))
    ob = ob[ob.primary_analysis == "yes"]
    for role, df in (("rct", st), ("external", ob)):
        for r in df.itertuples():
            j["estimates"].append({"label": r.source_id, "role": role, "effect_measure": "HR", "estimate": float(r.hr),
                "ci_lower": float(r.hr_lo), "ci_upper": float(r.hr_hi), "ci_level": float(r.ci_level), "se_log": None,
                "population": r.population, "treatment_contrast": "rosuvastatin vs placebo" if role == "rct" else "statin use vs non-use (nonrandomised)",
                "outcome": r.outcome, "follow_up": r.followup, "estimand_type": EST.get(r.source_id, "other"),
                "source_doi": DOI[int(r.pmid)], "source_locator": f"PMID {int(r.pmid)}; quoted: {r.quote_hr}",
                "verification_level": VER.get(r.source_id, "abstract")})
    j["estimates"][1]["treatment_contrast"] = "rosuvastatin vs placebo"
    j["stage_c"] = {"judgement": "not_credible", "reasons": {
        "confounding": "nonrandomised statin use; healthy-user and indication bias plausible",
        "treatment_definition": "time-varying, as-treated exposure (e.g. Mozaffarian 2004) vs randomised assignment",
        "outcome": "all-cause death in all sources", "population": "observational cohorts include patients unlike trial populations",
        "negative_controls": "no negative-control outcomes available in the published aggregates"},
        "uncertainty": "high", "assessor": "DEMONSTRATION ONLY (mirrors the R1 manuscript reasoning; not an independent expert judgement)", "date": "2026-11-22"}
    return j


def magnesium():
    j = base("magnesium-ami-r1", "IV magnesium in acute MI: large trials vs small trials (R1 empirical case)", "OR",
             "patients with suspected acute myocardial infarction", "IV magnesium vs control", "death (as extracted by Li 2007)", "short-term (trial-specific)")
    li = pd.read_csv(os.path.join(D, "magnesium_li2007_R1.csv")).sort_values(["year", "id"]).reset_index(drop=True)
    y, s = log_or(li.e_treat, li.n_treat, li.e_ctrl, li.n_ctrl)
    for k, r in li.iterrows():
        j["estimates"].append({"label": f"{r.study} {r.year}", "role": "rct" if r.large_trial else "external", "effect_measure": "OR",
            "estimate": float(np.exp(y[k])), "ci_lower": None, "ci_upper": None, "ci_level": None, "se_log": float(s[k]),
            "population": "acute MI", "treatment_contrast": "IV magnesium vs control", "outcome": "death", "follow_up": "trial-specific",
            "estimand_type": "ITT", "source_doi": "10.1002/14651858.CD002755.pub2",
            "source_locator": f"Li 2007 Cochrane CD002755 via metadat::dat.li2007 (row id {int(r.id)}); log OR from 2x2 counts, 0.5 correction if zero cell",
            "verification_level": "secondary"})
    j["stage_c"] = {"judgement": "not_credible", "reasons": {
        "confounding": "small trials randomised but at high risk of small-study and publication bias",
        "treatment_definition": "dosing and timing differ from ISIS-4/MAGIC", "outcome": "death in all trials",
        "population": "MAGIC randomised high-risk patients directly and found no benefit",
        "negative_controls": "not available"}, "uncertainty": "moderate",
        "assessor": "DEMONSTRATION ONLY (mirrors the R1 manuscript reasoning; not an independent expert judgement)", "date": "2026-11-22"}
    return j


def synthetic(aid, yE, sE, judgement):
    j = base(aid, f"Synthetic illustration ({aid})", "HR", "synthetic", "synthetic treatment vs control", "synthetic outcome", "synthetic")
    for i, (yy, ss) in enumerate(zip([-0.05, 0.0], [0.05, 0.06])):
        j["estimates"].append(dict(label=f"Synthetic RCT {i+1}", role="rct", effect_measure="HR", estimate=float(np.exp(yy)), ci_lower=None, ci_upper=None,
            ci_level=None, se_log=ss, population="synthetic", treatment_contrast="synthetic treatment vs control", outcome="synthetic outcome",
            follow_up="synthetic", estimand_type="ITT", source_doi="not applicable (synthetic)", source_locator="R1/software_s1/benchmark/make_inputs.py", verification_level="synthetic"))
    for i, (yy, ss) in enumerate(zip(yE, sE)):
        j["estimates"].append(dict(j["estimates"][0], label=f"Synthetic external {i+1}", role="external", estimate=float(np.exp(yy)), se_log=ss))
    j["stage_c"] = {"judgement": judgement, "reasons": {k: f"synthetic illustration: assumed {'adequate' if judgement == 'credible' else 'inadequate'}" for k in
                    ("confounding", "treatment_definition", "outcome", "population", "negative_controls")},
                    "uncertainty": "illustrative", "assessor": "DEMONSTRATION ONLY (synthetic)", "date": "2026-11-22"}
    return j


if __name__ == "__main__":
    jobs = {"statins_job.json": statins(), "magnesium_job.json": magnesium(),
            "synthetic_credible_job.json": synthetic("synthetic-compatible", [-0.08, -0.02, -0.05], [0.04, 0.05, 0.06], "credible"),
            "synthetic_not_credible_job.json": synthetic("synthetic-conflict", [-0.9, -1.1, -0.8], [0.08, 0.1, 0.09], "not_credible")}
    for f, j in jobs.items():
        json.dump(j, open(os.path.join(OUT, f), "w"), indent=1, ensure_ascii=False)
    print(list(jobs))
