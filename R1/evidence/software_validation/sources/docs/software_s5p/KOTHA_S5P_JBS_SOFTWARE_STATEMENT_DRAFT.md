# KOTHA — draft software statement for the JBS revision (card H; draft only)

Status: DRAFT for the author. Not inserted into any manuscript file. Built only from rows of
`docs/software_s5/KOTHA_S5_JBS_CLAIM_EVIDENCE_MATRIX.md` that are SUPPORTED (with their scope wording), plus rows
13 (availability) and 14 (licence), which became verifiable after S5-P (see the update table below).
Rows 2 and 4 (PARTIAL) are included only with their mandatory qualifiers; rows 5, 7, 8 (as a benefit claim) and 12
are not used except to state the negative or untested status.

## Proposed text (Software availability)

The workflow is implemented in the open-source software KOTHA (version 0.2.0rc1, MIT licence for the KOTHA code;
third-party runtime components keep their own licences). KOTHA is a decision and reporting workflow, not a new
estimator: it applies a normal–normal random-effects synthesis and established borrowing methods (fixed-alpha and
normalised power priors, robust MAP) through a single frozen computation engine (SHA-256 7b7d07f4…a2e7ef). It is
available as a Python package (https://pypi.org/project/kotha/0.2.0rc1/), as a static web application that runs in
the browser without installation (https://bougtoir.github.io/kotha/), and as source code
(https://github.com/bougtoir/kotha), archived at Zenodo (https://doi.org/10.5281/zenodo.24459449).

On Linux, the package and the web application reproduced the values reported in this article from the same engine
(web application vs article values: 1,320/1,320 comparisons, maximum absolute difference 2.0e-15; package vs an
independent hand-coded reference: 1,331/1,331). Comparisons with independent R implementations were not uniformly
in agreement: metafor 33/33, bayesmeta 130 of 132, RBesT robust-MAP weights 255 of 264, and an adaptive-quadrature
reference 1,329 of 1,331 (differences attributable to the bounded heterogeneity grid); these 13 discrepant rows are
reported in the supplementary validation files. Testing covered Linux desktop browsers and emulated mobile profiles,
and Python 3.10–3.13; an earlier version (0.1.0) was run on Windows Server 2022, and Windows 11 and macOS were not
tested.

Edited or internally inconsistent result files are rejected when re-imported; one class of edit is detectable only
when the original job file is supplied, and file hashes do not establish authorship or provenance. The web
application processes aggregate data in the browser and, as released, sends no analysis data to a server (aggregate
data only; not a guarantee for every deployment or browser). Using KOTHA requires no analysis code but more input
fields than a manual analysis (123 vs 85; 70 for a basic Bayesian analysis). No study with human users was
performed, so no claim is made about time, errors or usability; automated accessibility checks found no contrast
or control-name violations, which does not establish accessibility compliance. In the simulations reported here,
the workflow showed no net decision advantage over robust MAP with the same observable screen, and the design
credibility criterion was not met (0.4895 < 0.5).

## Matrix update after S5-P (rows 13 and 14)

| # | Previous status | Status now | Evidence |
|---|---|---|---|
| 13 Availability | NOT YET TRUE | SUPPORTED | `KOTHA_S5P_PUBLICATION_RECORD.md`: public repo b1659165 (+ DOI-only follow-up commit), Pages live-file hashes, GitHub pre-release, TestPyPI/PyPI hashes equal release assets, DataCite record 10.5281/zenodo.24459449 (findable) |
| 14 Licence | PENDING (card A) | SUPPORTED for KOTHA-original code | card A = YES (`docs/software_s5l/KOTHA_S5L_AUTHOR_DECISION_RECORD.md`); third-party components under their own licences |

Before insertion: check the journal's current instructions for software/data availability sections and word limits,
and decide where the statement goes (main text vs availability statement). Not legal advice.
