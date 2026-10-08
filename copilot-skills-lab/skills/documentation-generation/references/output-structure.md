# documentation-generation — skill reference: output structure

Rules for where outputs go and which files are created.

## Output root resolution

Three steps, in order. The first match wins.

1. **A path the user gives in the request.** Example: "write to `analysis/CR-2026-089/`". Honor it verbatim.
2. **An existing `analysis-index.md` whose title or request matches the current subject.** Search `**/analysis-index.md` across the workspace (excluding `simple-agents/.github/`). If one matches, update in place. If several match, list the candidates and ask the user which to use.
3. **Fallback.** `analysis/<slug>/` at the root of the workspace folder that holds the analyzed sources (or the folder with `documents/`, if present). `<slug>` is the change id in lowercase kebab-case if given, otherwise the program/job name, otherwise a short topic slug.

**Never** write outputs into `simple-agents/.github/`. **Never** edit source files during analysis.

**State** the chosen output root in the first line of the chat answer.

## Files to create

| File | Create when | If not, where does the content go |
|---|---|---|
| `analysis-index.md` | Anything is written to the workspace | Chat-only (simple question) → no file |
| `impact.md` | Impact section would exceed ~80 lines | Section in the index |
| `traceability.md` | Chain has more than ~10 rows | Section in the index |
| `programs/<MEMBER>.md` | Program analyzed in depth | Row in the index Findings |
| `jobs/<JOB>.md` | Job analyzed step by step | Row in the index |
| `implementation.md` | User asks for implementation implications | Not created |
| `tasks.md` | User asks for a task breakdown | Not created |
| `diagrams.md` | A Mermaid diagram is supported by evidence | Not created |

**Never create empty files or "N/A" files.** Register every file in the index.

## "Analyzed in depth"

A program is "analyzed in depth" when:
- Its source was read in full.
- Its processing flow for the in-scope question was traced.
- Its copybooks, calls, and data accesses were each examined or listed in `Required next:`.

A program only seen through a reference, a search hit, or a partial read gets a row in the index, not a file.

A job is "analyzed step by step" when every step was read with its program, DD statements, and conditions.

## Project set (when the index has `Set type: project`)

Flat `01`–`07` files at the project root:

| File | Content |
|---|---|
| `analysis-index.md` | `Set type: project`, file registry, counts, Blocking Required next, version history |
| `01_overview.md` | Objective, scope, components, phase, mode, overall confidence |
| `02_analysis.md` | Requirements (REQ-nn), current behavior, impact, findings, Sources, traceability |
| `03_implementation_plan.md` | Order of work, per-artifact changes, proposed snippets marked `Proposal - Not validated in the current environment.` |
| `04_tasks.md` | TSK-nn register |
| `05_progress.md` | Phase, per-artifact status, blockers, next actions, update log |
| `06_open_questions.md` | Full Required next register with Q-nn IDs |
| `07_anomalies.md` | ANO-nnn register (created only when an anomaly is being logged) |

Project-set rules:
- Always write `analysis-index.md` and `01` through `06`.
- IDs (REQ-, Q-, TSK-, ANO-) are never renumbered or deleted; transition to Answered / Obsolete / Done / Closed / Rejected.
- Append exactly one Version history entry per run.

## Chat-answer rules

- First line: output root path.
- Then (shape depends on the entry prompt; see each prompt's Final answer section):
  - Short summary (2–4 lines).
  - Mode (full/partial).
  - Files written.
  - Counts (not full lists) for impact, dependencies, etc.
  - Overall confidence.
  - `Required next:` with Blocking entries in full.
- **Do not** restate what was written to files. Full lists live in the files.

## When a file would be empty

Skip it. No "N/A" files. If a section the index would normally hold is empty, omit the section.

## Version history

Append one entry per run:

```markdown
## Version history
| Date | Reason | Files | Summary |
|---|---|---|---|
| 2026-10-08 | /analyze-program ZZBILL01 | analysis-index.md, programs/ZZBILL01.md | Initial documentation; 3 Confirmed findings; 2 Blocking Required next |
```

Never rewrite earlier entries.

See also:
- `provenance.md`
- `required-next-format.md`
- `../templates/analysis-index.template.md`
- `../../../shared/references/evidence-rules.md`
