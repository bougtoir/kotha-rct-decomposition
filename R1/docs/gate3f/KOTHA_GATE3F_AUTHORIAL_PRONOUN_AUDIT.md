# Gate 3F — Authorial pronoun audit

Rule: the author is referred to as I / my / me. Quotations, bibliographic titles and descriptions of other teams are not changed.

## Changes

| File | Authorial plural before | After |
|---|---:|---:|
| manuscript_R1.md | 24 | 0 |
| supplement_R1.md | 2 | 0 |
| response_R1.md | 0 | 0 |
| cover_letter_R1.md | 0 | 0 |
| title_page_R1.md | 0 | 0 |

Where "we" would have read awkwardly as "I", the sentence was made impersonal instead: "This revision makes three contributions. First, it restates … Second, it re-analyses … Third, it reports …"; "the claim of the original submission"; "the confirmatory simulation shows". All other cases became "I" with verbs unchanged (past tense or "I recommend", "I do not claim").

## Residual scan of the generated files

Regex `\b(we|our|us|ours|ourselves)\b` (case-insensitive) over all `word/*.xml` parts (body, tables, captions, headers, footers, footnotes, text boxes) of each DOCX and all slide XML of the PPTX:

| File | Hits |
|---|---:|
| KOTHA_JBS_R1_MANUSCRIPT(_FINAL).docx | 0 |
| KOTHA_JBS_R1_SUPPLEMENTARY_MATERIAL / _FINAL.docx | 0 |
| KOTHA_JBS_R1_RESPONSE_TO_REVIEWERS(_FINAL).docx | 0 |
| KOTHA_JBS_R1_COVER_LETTER(_FINAL).docx | 0 |
| KOTHA_JBS_R1_TITLE_PAGE.docx | 0 |
| KOTHA_JBS_R1_MAIN_TABLES.docx | 0 |
| KOTHA_JBS_R1_MAIN_FIGURES.pptx | 0 |

**Zero residual authorial plural pronouns.** Exceptions ledger: empty (the quoted reviewer comments in the response contain no first-person plural; "our findings do not prove causality" from Mozaffarian is quoted only in the Gate 3F extraction report, not in the submission files).
