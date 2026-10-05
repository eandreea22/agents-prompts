---
description: 'Where analysis outputs go and how they are structured: output location discovery, file selection, analysis-index.md and per-program templates, version history. Read before creating or updating analysis files.'
applyTo: '**/analysis-index.md'
---
# Analysis outputs

Citation, provenance, `Required next:`, and finding formats are in [traceability.instructions.md](traceability.instructions.md).

`applyTo` matches only `analysis-index.md`. A folder pattern such as `**/analysis/**/*.md` would also match converted sources stored under a folder named `analysis`.

## Output location

This is the only resolution order. The agent and every prompt follow it and do not define their own. Choose the output root in this order:

1. A path the user gives in the request.
2. An existing analysis folder for this topic: a folder whose `analysis-index.md` matches the subject on title or request (search `**/analysis-index.md`). If there are several candidates, list them and ask which one to use.
3. Fallback: `analysis/<slug>/` at the root of the workspace folder that holds the analyzed sources. `<slug>` is the change id in lowercase kebab-case if given, otherwise the program or job name, otherwise a short topic.

- Never write outputs into `.github/`.
- State the chosen output root in the first line of the chat answer.
- Edit only files inside the output root. Never edit sources, converted Markdown, or `.github/` files during analysis.

## Earlier analyses

- Any earlier analysis document of the subject, in any format (an `analysis-index.md` set, a legacy analysis, a report, or notes), is a hypothesis: Inference at most until the current sources confirm it. Cite it as a document in Sources.
- Update an earlier `analysis-index.md` set in place (step 2 above).
- Never overwrite or edit an earlier analysis in a different format. Create a new output root (step 3), link the earlier document from the new index, and record it in the Version history as the previous version.

## Which files to create

| File (in the output root) | Create when | Otherwise |
|---|---|---|
| `analysis-index.md` | Anything is written | Chat-only answers (simple questions) write nothing |
| `impact.md` | The impact section would exceed about 80 lines | Section in the index |
| `traceability.md` | The traceability chain has more than about 10 rows | Section in the index |
| `programs/<PROGRAM-ID>.md` | A program is analyzed in depth | Row in the index Findings |
| `jobs/<JOB>.md` | A job is analyzed step by step | Row in the index |
| `implementation.md` | The user asks for implementation implications and current behavior is understood | Not created |
| `tasks.md` | The user asks for a task breakdown | Not created |
| `diagrams.md` | A Mermaid diagram is supported by evidence (a partial diagram says so) | Not created |

- A program is "analyzed in depth" when its source (original or converted Markdown) was read in full, its processing flow for the in-scope question was traced, and its copybooks, calls, and data accesses were each examined or listed in `Required next:`. A program only seen through a reference, a search hit, or a partial read gets a row in the index, not a file. A job is "analyzed step by step" when every step was read with its program, DD statements, and conditions.
- Never create empty files or "N/A" files.
- Put open questions in `Required next`, not in a separate file.
- Register every file you create in the index.

## analysis-index.md template

```markdown
# Analysis: <title>

## Request and scope
<request as understood; in scope; out of scope>

## Mode and status
- Mode: full | partial (reason for partial)
- Overall confidence: <label> (<0-100>) - <justification>
- Last updated: YYYY-MM-DD

## Summary

## Impact classification
<direct, indirect, potential; each item with its reason and label>

## Findings
<significant findings in the finding format; one row or link per program or job>

## Sources
<provenance table, one row per analyzed artifact>

## Traceability
<traceability chain table, or a link to traceability.md>

## Required next
<mirror of the chat "Required next:" block, Blocking first>

## Version history
```

- Partial mode lowers the overall confidence, emphasizes missing artifacts, and avoids strong conclusions.

## Per-program template

Use one file per program, `programs/<PROGRAM-ID>.md`. Never combine programs in one file. Label every statement; write `Unknown - To be confirmed` for anything not visible.

```markdown
# <PROGRAM-ID>

## Purpose
## Role in the analyzed scope
## Inputs
## Outputs
## Called programs
## Calling programs (if inferable)
## Copybooks
## Files, tables, and interfaces
## Main processing flow
## Key sections and paragraphs
## Observations and risks
## Missing dependencies
## Evidence
<reference blocks; list the source sections, copybooks, JCL members, and documents used>
## Confidence
- Label and score: <label> (<0-100>)
- Rationale:
- Unresolved uncertainties:
## Review areas
<areas to validate in future review cycles>
```

- For `jobs/<JOB>.md`, use the same headings adapted to the job: steps and programs executed, DD statements and datasets, PROCs and symbolics, restart and recovery points.

## Version history

- Append an entry each time the analysis set is created or updated; never rewrite or delete earlier entries.
- Record creation, major updates, scope changes, and confidence changes.

| Date | Reason | Files | Summary |
|---|---|---|---|
| YYYY-MM-DD | <why the analysis was created or updated> | <files created or changed> | <what changed, including confidence changes> |
