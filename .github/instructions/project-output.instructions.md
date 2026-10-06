---
description: 'Project-mode file set and templates'
---
# Project output set

Used by `/project-analysis` and `/log-anomaly`, and by any prompt that finds `Set type: project` in an `analysis-index.md`. Citation, provenance, `Required next:`, finding format, and the traceability chain are in [traceability.instructions.md](traceability.instructions.md); the index, per-program template, and version-history table are in [analysis-output.instructions.md](analysis-output.instructions.md). Do not restate them.

## Project root

1. A path the user gives in the request.
2. Otherwise `analysis/` at the root of the workspace folder that holds `documents/` (or the analyzed sources if there is no `documents/`); files go directly in it.
3. If `analysis/analysis-index.md` exists for a different project, ask the user, or use `analysis/<project-slug>/`.

Never write into `.github/`. Never edit sources. Edit only files inside the project root.

## File set

| File | Content |
|---|---|
| `analysis-index.md` | Index template plus the additions below |
| `01_overview.md` | Title, user description, business objective, scope in/out, functional and technical overview, components, phase (Analysis, Development, Testing, Closed), mode, overall confidence |
| `02_analysis.md` | Requirements (REQ-nn from the description and documents, with Source ID), current behavior, impact direct/indirect/potential (reason + label), findings (finding format), document/code conflicts, Sources provenance table, traceability chain |
| `programs/<MEMBER>.md`, `jobs/<JOB>.md` | Only direct-impact artifacts (programs and copybooks; jobs) whose source was read in full: per-program template plus `## Required modifications` |
| `03_implementation_plan.md` | Order of work, per-artifact change list, code snippets, compile/bind/test/rollback considerations |
| `04_tasks.md` | TSK-nn register |
| `05_progress.md` | Phase, per-artifact status, blockers, next actions, update log |
| `06_open_questions.md` | Full Required next register, Q-nn |
| `07_anomalies.md` | Created only by `/log-anomaly`; ANO-nnn register |
| `diagrams.md` | Optional; same rule as analysis-output |

- A project run always writes `analysis-index.md` and `01`-`06`. A section without evidence states `Unknown - To be confirmed` and links the Q-nn that would resolve it. Never create empty files.
- An artifact seen only by reference, search hit, or partial read gets a row in `02_analysis.md`, not a file.
- Copybook variant of `programs/<MEMBER>.md`: describe the fields and levels changed, the programs that use the copybook, and the list of programs to recompile.

## analysis-index.md additions

```markdown
- Set type: project
- Phase: <Analysis | Development | Testing | Closed>
- Open anomalies: <count of ANO-nnn not Closed or Rejected> (link 07_anomalies.md, or "none logged")

## Files
| File | Purpose | Last updated |
|---|---|---|

## Required next
<Blocking items only, in the full format; link 06_open_questions.md for all items>
```

Keep the template's Version history section; one entry per run.

## Required modifications (programs/<MEMBER>.md, jobs/<JOB>.md)

Add after `## Key sections and paragraphs`:

```markdown
## Required modifications
| # | Location | Current | Change | Why | Label |
|---|---|---|---|---|---|
| 1 | <paragraph / field / src:n> | `<quoted current text>` | <proposed change> | REQ-nn | <label> (<0-100>) |
```

Every row is backed by a reference block in `## Evidence`. No row without a requirement ID; if the requirement is unclear, link a Q-nn instead.

## Code snippets (03_implementation_plan.md)

- Only for direct-impact artifacts whose source was read in full.
- Heading per snippet: `Proposal - Not validated in the current environment.`
- Cite `Source:`, `Paragraph:`, `Line: src:<n>` (`md:<n>` only if Markdown was read), then the current text verbatim, then the proposed text.
- COBOL fixed format: columns 1-6 sequence area kept as in the source, column 7 indicator (`*`, `-`, `D`, or space), Area A columns 8-11 (division, section, paragraph names, FD, 01/77 levels), Area B columns 12-72 (statements, subordinate levels); nothing past column 72.
- JCL: nothing past column 71; continue an operand by ending the line after a comma and resuming in columns 4-16 on a `//` line; comments as `//*`.
- Never edit sources. Snippet status is never beyond `Proposed`.

## 04_tasks.md

| ID | Description | Category | Artifact | Depends on | Links | Status |
|---|---|---|---|---|---|---|
| TSK-01 | ... | analysis, dev, test, doc, or deploy | <member> | TSK-nn or - | REQ-nn, Q-nn, ANO-nnn | To do, In progress, Blocked, or Done |

## 05_progress.md

- Phase and per-artifact status. `Implemented`, `Reviewed`, `Compiled`, `Tested`, and `Production validated` are set only when the user reports them, written as `<status> (reported by user YYYY-MM-DD)`. Never infer them.
- Blockers (Blocking Q-nn, open Blocking/Major ANO-nnn), next actions, and an update log (date, run, change).

## 06_open_questions.md

Each item uses the full Required next format plus:

```text
Q-01 [Blocking | Non-blocking]
<full Required next fields>
Status: Open | Answered | Obsolete
Answer: <filled by the user>
Date: YYYY-MM-DD (raised) / YYYY-MM-DD (answered)
```

Blocking first. In a project set this file replaces the rule "open questions only in Required next", and the Q-nn IDs replace the sequential Required next numbering. On a re-run read user answers here first.

## 07_anomalies.md

```text
ANO-001
Date: YYYY-MM-DD        Reported by: <name or Unknown>
Environment: <as reported>        Test case: <id or Unknown>
Steps / input: <as reported; mask personal and sensitive data>
Expected: <behavior> (source: REQ-nn or document reference)
Actual: <as reported>
Evidence: <only the user's logs and messages; never invent codes or abends>
Confirmed fact: <optional; what the source shows, e.g. "check absent at src:n"> or none
Suspected cause: <program / paragraph / cause> - <label> (<0-100>)
Severity: Blocking | Major | Minor | Cosmetic
Status: New | Analyzing | Fix proposed | Awaiting retest | Closed | Rejected
Linked: TSK-nn, Q-nn
Resolution: <filled when closed>
```

- Severity: `Blocking` stops testing or a release; `Major` wrong results or a failed function with no acceptable workaround; `Minor` wrong behavior with a workaround or limited effect; `Cosmetic` layout, text, or messages only.
- Status transitions: New -> Analyzing -> Fix proposed -> Awaiting retest -> Closed; Awaiting retest -> Analyzing on a failed retest; any status -> Rejected with the reason.
- `Closed` requires a Resolution stating what was fixed, or `Unknown - To be confirmed`. `Closed` and any "fixed" fact are written only as `reported by user YYYY-MM-DD`.

## ID stability

- REQ-nn, Q-nn, TSK-nn, and ANO-nnn are assigned once and never renumbered, reused, or deleted. New items take the next free number.
- REQ-nn come from the project description (the change itself is REQ-01) and from `documents/`; keep each document's own ID (for example `BR-02`) in a Source ID column.
- Close items by status: Q- `Answered` or `Obsolete`; TSK- `Done`; ANO- `Closed` or `Rejected`. Keep the row and add the reason.
- Update the set in place on a re-run; the existing set is a hypothesis until the current sources confirm it.

## Version history

Append exactly one entry to the index Version history per run (`/project-analysis` or `/log-anomaly`), listing files changed and ID changes (for example `Q-01 Answered, TSK-04 added`), and add the same line to the `05_progress.md` update log. Never rewrite earlier entries.
