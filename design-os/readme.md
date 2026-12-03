# Design-OS Search — GenAI for Manufacturing Equipment Automation

Release package for the question-driven Design-OS search of the hybrid
systematic review *"Generative and Agentic AI for Manufacturing Equipment and
Automation: A Taxonomy-Driven Hybrid Systematic Review"*. This search produced
the author-audited primary reference corpus that the synthesis, taxonomy, and
maturity map draw on. The database search lives in
[`../prisma-slr/`](../prisma-slr/readme.md).

The review uses the [Design-OS](https://github.com/bankh/design-os)
workflow for literature identification and verification. Four Design-OS stages appear in the review-methodology figure of
the paper (gray italics in `RepoAssets/review_workflow.png`), and the
folders below are organized by those stages.

## Contents

```
design-os/
├── lit/
│   ├── search-log.md                    SLR-grade log: one row per run (engine, date, question, filters, hits, screened in)
│   ├── scholar-prompts.md               Q0–Q6: initial landscape questions with the returned hits (70)
│   ├── scholar-prompts-focused.md       QF1–QF5: gap-driven focused questions with the returned hits (50)
│   ├── deep-research-prompts.md         Single-report deep-research prompt, initial landscape phase
│   ├── deep-research-prompts-focused.md Single-report deep-research prompt, gap-filling phase
│   ├── references.bib                   Verified reference corpus; every entry carries its verification tag
│   └── evidence_workbook.xlsx           Claim-to-source record for the corpus (.csv copy alongside)
└── specs/2026-07-15-genai-equipment-automation-review/
    ├── spec.md                          Literature search specification: scope, questions, criteria, verification and classification rules
    └── visuals/table1-data.md           Taxonomy and maturity assignments behind the heatmap and Appendix B
```

## Stage-to-file map

| Design-OS stage (figure label) | PRISMA phase | Files | Paper location |
|---|---|---|---|
| `literature-search` | Identification | `scholar-prompts.md` (Q0–Q6), `deep-research-prompts.md`, `search-log.md` | Sec. 2, Appendix A |
| `focused-literature` | Identification (gap-driven second pass) | `scholar-prompts-focused.md` (QF1–QF5), `deep-research-prompts-focused.md`, `search-log.md` | Sec. 2, Appendix A |
| `verify-references` | Eligibility | `references.bib` (verification tag in the comment after each entry key), `evidence_workbook.xlsx` | Sec. 2, reference list |
| `spec` | Scope and questions; classification rules for the retained literature | `spec.md`, `visuals/table1-data.md` | Sec. 2, Sec. 3, Appendix B |

## How the search was run

1. **Twelve natural-language questions.** Seven landscape questions
   (Q0–Q6) and five focused questions (QF1–QF5) were each pasted, one at a
   time, into a semantic literature-search engine. The question text, the
   rationale, and the hits returned are recorded verbatim in the two
   `scholar-prompts*.md` files. Window 2019–2026 for the landscape pass and
   2022–2026 for the focused pass. All runs were executed on 2026-07-15.
2. **AI-assisted discovery.** The two `deep-research-prompts*.md` files
   were each run once in two deep-research systems. Their outputs served
   for candidate identification only; nothing surfaced by them entered the
   corpus without verification against the primary document.
3. **Search log.** Every run, including low-yield runs, is one row in
   `search-log.md` with engine, date, question, filters, hits returned, hits
   screened in, and notes. This is the log referenced in Appendix A of the
   paper.
4. **Verification.** Each entry in `references.bib` carries a comment after
   its key stating how it was verified (`VERIFIED — PDF` for author-curated entries
   checked against the downloaded document, `VERIFIED` for records confirmed
   against the publisher or official link, `WEB-VERIFIED <date>` for web
   primaries). Where a report attributed
   a quantitative claim to a source and the claim is not on the page, the
   entry's `note` field says so and the number is not cited from that source.
5. **Evidence workbook.** `evidence_workbook.xlsx` ties the claims assessed
   in the review to their sources. Each of its 332 rows holds one verbatim
   passage from one page of a source PDF, the page locator, the section,
   the source version where it matters, the checksum of the file that was
   read, and the reviewers' interpretation of what the passage does and
   does not support. It covers 93 sources of the corpus. Passages were
   extracted with AI assistance and each was checked as contiguous text on
   the stated page; three passages from a scanned source were transcribed
   by hand. The `Guide` sheet defines every column.
6. **Specification.** `spec.md` defines the scope of the search, the
   questions it serves, the inclusion and exclusion criteria, and the rules
   for verifying and classifying the retained literature. `table1-data.md` is
   the maturity assignment table (capability × equipment × lifecycle,
   maturity level, evidence tier) that the heatmap is generated from.

## What is deliberately not included

- Working notes of the literature search (preliminary and focused literature
  notes and the reference-verification notes). Their verified outcome is
  `references.bib`.
- The raw deep-research reports. They are identification aids whose
  claims were individually verified before use; the verified outcome is
  `references.bib`.
- The Design-OS command files. They are versioned in the
  [design-os](https://github.com/bankh/design-os) repository.
- Reference PDFs, for redistribution reasons. Every entry carries a DOI,
  arXiv ID, or URL.

## Reusing the protocol

The prompt files are written to be re-run. To extend the corpus, paste a
question into a semantic search engine that accepts a full natural-language
research question, add one row to `search-log.md`, and verify every
candidate against its primary document before adding it to
`references.bib` with a verification tag.
