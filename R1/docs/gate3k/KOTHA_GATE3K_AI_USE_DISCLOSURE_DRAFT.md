# Gate 3K — Declaration of generative AI use (DRAFT, awaiting author approval)

## Policy checked (2026-11-30, saved in `data/raw/journal/`, ledger `data/raw/ACQUISITION_LEDGER_GATE3K.csv`)

| Source | Status | Relevant requirement |
|---|---|---|
| Taylor & Francis AI Policy, https://taylorandfrancis.com/our-policies/ai-policy/ | retrieved (HTTP 200) | AI tools must not be authors. Authors must acknowledge any use of generative AI "through a statement that includes: the full name of the tool used (with version number), how it was used and the reason for use". Authors should not submit work where AI replaced core author responsibilities, e.g. "Text or code generation without rigorous revision". "Some journals may not allow use of Generative AI tools beyond language improvement", so the journal's own instructions must be read. |
| T&F Author Services, Defining authorship, https://authorservices.taylorandfrancis.com/editorial-policies/defining-authorship-research-paper/ (modified 2026-11-11) | retrieved (HTTP 200) | Add a "Declaration of generative AI use" statement in the article; it must include the tool name and version and confirmation that the authors checked the tool's terms of use; for copyediting use, confirmation that the authors take full responsibility for the integrity of the whole content, including the accuracy of references; original and revised versions must be retained. |
| JBS Instructions for Authors, https://www.tandfonline.com/action/authorSubmission?show=instructions&journalCode=lbps20 | **NOT VERIFIED** (HTTP 403 from this VM) | Whether JBS restricts AI use beyond language improvement is unknown. The author must check this page before submission. |

## Actual AI use (from repository records)

- All 76 commits that touch `rct-decomposition/` in the working repository are authored by "Devin AI" (devin-ai-integration bot), from the original submission package (2026-08-29) through the R1 revision (2026-11-21 onwards).
- Devin (Cognition AI) wrote and ran the analysis, simulation and software code; retrieved and checked source records and references; drafted and revised the manuscript, supplement, response and cover letter; produced figures and tables from code; and ran the audits — under the author's written instructions.
- The task instructions supplied by the author may themselves have been drafted with another tool. This is not recorded in the repository and is left for the author to state.
- The model or version identifier of Devin is not recorded in the repository and is left for the author to state, as T&F requires a version.

## Draft statement (inserted in the manuscript and referenced on the title page, marked DRAFT)

> Devin (Cognition AI), an autonomous AI software-engineering agent [AUTHOR TO CONFIRM: version or model identifier], was used under the author's direction to write and run the analysis, simulation and software code, to retrieve and check source records and references, to draft and revise the text of the manuscript, supplementary material, response to reviewers and cover letter, to produce the figures and tables from the analysis code, and to run consistency audits. [AUTHOR TO CONFIRM: any other generative AI tools used, with name, version and purpose.] The author directed the work, [AUTHOR TO CONFIRM: reviewed and revised all AI-generated text and code and checked the terms of use of the tool,] and takes full responsibility for the integrity of the whole content, including the accuracy of the references. No AI tool is an author of this article.

## Author decisions required

1. Approve or edit the statement; remove the bracketed items once confirmed, or state that a confirmation cannot be given.
2. Check the JBS instructions: if JBS limits AI use to language improvement, the extent of AI use described above must be raised with the editor before submission; a disclosure alone may not be sufficient.
3. Confirm that original and revised versions are retained (the working repository history keeps them).
