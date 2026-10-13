# Template: per-program documentation

Rendered by `documentation-generation` at `programs/<MEMBER>.md` under the output root, from `cobol-analysis` evidence. One file per program; never combine programs.

Label every statement; write `Unknown - To be confirmed` for anything not visible in the source. Use the reference blocks from `shared/templates/finding-format.md`.

```markdown
# <MEMBER>

## Purpose
<One paragraph on what the program does. From source and comments.
 Record author / date / status from IDENTIFICATION DIVISION if present.>

## Role in the analyzed scope
<Why this program is relevant to the current analysis.>

## Inputs
<Files, DB2 tables, COMMAREA, MQ messages the program consumes.
 Cite each with the appropriate reference block.>

## Outputs
<Files, DB2 tables, COMMAREA, MQ messages the program produces.>

## Dependencies
| From | Edge | To | Evidence | Status | Label |
|---|---|---|---|---|---|
| <MEMBER> | <COPY / SQL INCLUDE / CALL static / CALL dynamic / CICS LINK / CICS XCTL / SELECT-ASSIGN DD / TABLE / QUEUE> | <target> | src:<n> | <Resolved / Unresolved / System / Dynamic-unknown> | <Confirmed / Inference (0-100) / Unknown> |

<Forward edges only. For a copybook with its own file, name `copybooks/<CBK>.md`
 as backticked text in the To cell.>

## Calling programs
<Only when impact-analysis evidence exists in this run: callers found, each
 with file and src:n. State: "The workspace may not hold every caller."
 Otherwise omit this section.>

## Files, tables, and interfaces
<DB2 tables, VSAM files, CICS resources, MQ queues. Cite each.>

## Main processing flow
<Named paragraphs or sections in the order the main driver invokes them.
 One line each. Use `src:<n>` citations where visible.>

## Key sections and paragraphs
<Deeper detail on the paragraphs that carry the business logic
 (branches, loops, error paths). Use the finding format for anything
 that reads as a defect, risk, or ambiguity.>

## Observations and risks
<Significant findings in the five-field format. See
 `shared/templates/finding-format.md`.>

## Missing dependencies
<Dependencies named by this program but not present in the workspace.
 Mirror in Required next.>

## Evidence
<Reference blocks for the source sections, copybooks, JCL members,
 and documents actually read for this file.>

## Confidence
<Overall label + 0-100 score + one-line justification + unresolved
 uncertainties. Based on documentation and code reviewed, dependency
 completeness, consistency, artifact availability.>

## Review areas
<Points to validate in future review cycles. Not findings; items the
 agent could not confirm from the current workspace.>
```

## Project-set variant (`## Required modifications`)

When this template is used inside a project set, add after `## Key sections and paragraphs`:

```markdown
## Required modifications
| # | Location | Current | Change | Why | Label |
|---|---|---|---|---|---|
| 1 | <paragraph / field / src:n> | `<quoted current text>` | <proposed change> | REQ-nn | <label> (<0-100>) |
```

Every row backed by a reference block in `## Evidence`. No row without a requirement ID; if the requirement is unclear, link a `Q-nn` instead.

## Rules

- One program per file. Never combine.
- The file name is the member name (e.g., `programs/ZZPROG1.md`). The PROGRAM-ID is recorded inside the Purpose section if it differs.
- `## Dependencies`: one row per edge; statuses per `shared/references/dependency-search.md`. `Resolved` = target found in the workspace; `Unresolved` = named but not found (also in Required next); `System` = IBM or vendor module; `Dynamic-unknown` = target held in a variable and not determinable from source.
- Register the file in `analysis-index.md` under Files.
- Each update is recorded in the index Version history.
- Write paths as backticked text relative to the output root; no Markdown links.

See also:
- `.github/skills/cobol-analysis/references/cobol-rules.md`
- `shared/references/dependency-search.md`
- `shared/templates/finding-format.md`
- `shared/templates/required-next-format.md`
