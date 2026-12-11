# documentation-generation - reference: output structure

Rules for where outputs go and which files are created. Applies only after the Step 0 write guard in `.github/skills/documentation-generation/SKILL.md` has passed.

## Output root resolution

Three steps, in order. The first match wins.

1. **A path the user gives in the request.** Example: "write to `analysis/CR-2026-089/`". Honor it verbatim, unless it is inside a source folder or `.github/` (then stop and ask).
2. **An existing `analysis-index.md` whose title or request matches the current subject.** Search `**/analysis-index.md` across the workspace. If one matches, update in place. If several match, list the candidates and ask the user which to use.
3. **Fallback.** `analysis/<slug>/` at the root of the workspace folder that holds the analyzed sources (or the folder with `documents/`, if present). `<slug>` is the change id in lowercase kebab-case if given, otherwise the program/job name, otherwise a short topic slug.

All outputs go only under the output root. **Never** write into source folders, `documents/`, a documents folder the user declared for a retro set, or `.github/`. **Never** edit source files. The single exception is the rule branch in Step 3 of `.github/skills/documentation-generation/SKILL.md`, which appends one confirmed entry to `.github/skills/jcl-analysis/references/jcl-local-rules.md`; that run has no output root and writes nothing else.

**State** the chosen output root in the first line of the chat answer.

## Files to create

Paths are relative to the output root.

| File | Create when | Otherwise the content goes |
|---|---|---|
| `analysis-index.md` | Anything is written | No file (chat only) |
| `resolved-questions.md` | Created only when an item is resolved | Nothing; the item stays Open in the register |
| `programs/<MEMBER>.md` | COBOL program analyzed in depth | Row in the index Findings |
| `copybooks/<MEMBER>.md` | Copybook or DCLGEN analyzed in depth | Row in the index Findings |
| `jobs/<JOB>.md` | Job analyzed step by step | Row in the index |
| `impact.md` | Impact table exceeds ~15 rows or section ~80 lines | Section in the index |
| `traceability.md` | Chain has more than ~10 rows | Section in the index |
| `implementation.md` | User asks for implementation implications | Not created |
| `tasks.md` | User asks for a task breakdown | Not created |
| `diagrams.md` | A Mermaid diagram is supported by evidence | Not created |
| `ctd.md` | The user asks for a CTD (technical design document); the index records `Set type: ctd` | Not created |
| `tests/test-plan.md` | `test-planning` produced a plan in this conversation | Nothing; the plan stays in the `test-planning` chat answer |
| `tests/test-cases.md` | That plan holds at least one scenario | Nothing; cases are never written without a plan |
| `tests/test-data.md` | That plan recommends test data | Section in `tests/test-plan.md` |
| `tests/io-validation.md` | File-based testing is in scope for that plan | Not created |

**Never create empty files or "N/A" files.** Register every file in the index.

The four `tests/` files are conditional: each is written only from the `test-planning` evidence in the current conversation, never from the writer's own reasoning about which tests matter. `Actual result` and `Status` in `tests/test-cases.md` are rendered empty for the tester.

## "Analyzed in depth"

A program is analyzed in depth when:
- Its source was read in full.
- Its processing flow for the in-scope question was traced.
- Its copybooks, calls, and data accesses were each examined or listed in `Required next:`.

A copybook is analyzed in depth when its source was read in full and every 01-level layout was described.

A job is analyzed step by step when every step was read with its program, DD statements, and conditions.

An artifact only seen through a reference, a search hit, or a partial read gets a row in the index, not a file.

## Project set (when the index has `Set type: project`)

Flat files at the output root:

| File | Content |
|---|---|
| `analysis-index.md` | `Set type: project`, the `## Mode and status` block (including `Language:`), file registry, counts, Blocking Required next, version history |
| `01_overview.md` | Objective, scope, components, phase, mode, overall confidence, `Language:` |
| `02_analysis.md` | Requirements (REQ-nn) - the requirements source of truth - current behavior, impact, findings, Sources, traceability |
| `03_implementation_plan.md` | Order of work, per-artifact changes, proposed snippets marked `Proposal - Not validated in the current environment.` |
| `04_tasks.md` | TSK-nn register |
| `05_progress.md` | Phase, per-artifact status, blockers, next actions, update log |
| `06_open_questions.md` | Required next register with Q-nn IDs; holds only items with `Status: Open` |
| `resolved-questions.md` | Items resolved in an earlier or the current run, moved verbatim. Additional and conditional, not part of the mandatory set |

Project-set rules:
- Always write `analysis-index.md` and `01` through `06`. Per-artifact files (`programs/`, `copybooks/`, `jobs/`) follow the table above. `resolved-questions.md` is additional and conditional: unnumbered on purpose, written only once an item has actually been resolved, so it never becomes an empty file.
- `02_analysis.md` is the requirements source of truth (`REQ-nn`); `01_overview.md` owns scope. For a single-artifact set the index `## Summary` and `## Request and scope` hold the equivalent, and the index `## Required next` section is the open register.
- The task language is persisted, not remembered: a `Language: en | fr` field in the index `## Mode and status` block and in `01_overview.md`. On an update run the recorded value wins unless the user restates it; see `shared/references/language.md`.
- IDs (REQ-, Q-, TSK-) are never renumbered, reused or deleted; they transition to Answered / Obsolete / Done. A resolved `Q-nn` is **moved** to `resolved-questions.md`, not deleted, and its number stays reserved forever: a new question takes the next free number.
- Append exactly one Version history entry per run.

## CTD set (when the index has `Set type: ctd`)

One file at the output root:

| File | Content |
|---|---|
| `ctd.md` | The six CTD sections in order: Summary, Design, Data, Open points, Tests, Reference documents |

CTD rules:
- `Set type: ctd` sits in the index `## Mode and status` block, exactly as `Set type: project` does.
- `ctd.md` is **additional and conditional**: written only for a CTD request, never part of the mandatory set, and never an empty file. `analysis-index.md` is still written and still registers it.
- The CTD renders evidence the read-only skills already established and produces no new findings. Shape: `.github/skills/documentation-generation/templates/ctd.template.md`. Per-section evidence, label, depth and heading-language rules: `.github/skills/documentation-generation/references/ctd-rules.md`.
- Every program, copybook, job and file in scope gets a short entry; depth is produced only for an artifact the user names.

## Retro set (when the index is `index.md` with `Set type: retro`)

A document set rooted at `retro/<APP>/`, not at `analysis/<slug>/`. Its root resolution, files by phase, checkpoints and the handling of answered questions are in `.github/skills/documentation-generation/references/retro-set.md`; its row and file shapes are in `shared/templates/consolidation-rows.md`. The declared documents folder is a source folder: never written to.

## Chat-answer rules

- First line: output root path.
- Then: short summary (2-4 lines), mode (full/partial), files written, counts (not full lists), overall confidence, `Required next:` with Blocking entries in full.
- Last line: `Suggested next: <skill> - <reason>`.
- **Do not** restate what was written to files. Full lists live in the files.

## When a file would be empty

Skip it. No "N/A" files. If a section the index would normally hold is empty, omit the section.

## Version history

Append one entry per run:

```markdown
## Version history
| Date | Reason | Files | Summary |
|---|---|---|---|
| 2026-10-08 | /generate-documentation ZZBILL01 | analysis-index.md, programs/ZZBILL01.md | Initial documentation; 3 Confirmed findings; 2 Blocking Required next |
```

Never rewrite earlier entries.

See also:
- `.github/skills/documentation-generation/references/provenance.md`
- `.github/skills/documentation-generation/templates/analysis-index.template.md`
- `shared/templates/required-next-format.md`
- `shared/references/evidence-rules.md`
