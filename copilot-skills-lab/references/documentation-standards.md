# Documentation standards

Repository-wide reference. Rules for the shape and quality of analysis documents produced by any skill.

For the production rules, see `../../simple-agents/instructions/analysis-output.instructions.md` and `../../simple-agents/instructions/project-output.instructions.md`. For skill-local templates, see `../skills/documentation-generation/templates/`.

## File types and when to create them

| File | Create when |
|---|---|
| `analysis-index.md` | Any time something is written to the workspace. Chat-only answers write nothing. |
| `programs/<MEMBER>.md` | A program is analyzed in depth (source read in full, flow traced, deps mapped). |
| `jobs/<JOB>.md` | A job is analyzed step by step. |
| `impact.md` | The impact section would exceed ~80 lines. Otherwise it lives in the index. |
| `traceability.md` | The traceability chain has more than ~10 rows. Otherwise it lives in the index. |
| `implementation.md` | The user asked for implementation implications. |
| `tasks.md` | The user asked for a task breakdown. |
| `diagrams.md` | A Mermaid diagram is supported by evidence. Mark partial diagrams as partial. |

**Never** create empty or "N/A" files. Every file written must carry evidence-backed content.

## Project set (produced by `/generate-documentation` in project mode)

Flat `01`–`07` structure:

| File | Content |
|---|---|
| `analysis-index.md` | `Set type: project`, file registry, counts, Blocking Required next, version history |
| `01_overview.md` | Objective, scope, components, phase, mode, overall confidence |
| `02_analysis.md` | Requirements (REQ-nn), current behavior, impact, findings, Sources, traceability |
| `03_implementation_plan.md` | Order of work, per-artifact changes, proposed snippets marked `Proposal - Not validated in the current environment.` |
| `04_tasks.md` | `TSK-nn` register |
| `05_progress.md` | Phase, per-artifact status, blockers, next actions, update log |
| `06_open_questions.md` | Full `Required next:` register with `Q-nn` IDs |
| `07_anomalies.md` | `ANO-nnn` register (created only by `/log-anomaly` in the production approach; equivalent in the lab) |

## Output location

The output root is chosen in this order:

1. A path the user gives in the request.
2. An existing `analysis-index.md` folder whose title or request matches the current subject.
3. Fallback: `analysis/<slug>/` at the root of the workspace folder that holds the analyzed sources.

**Never** write into `.github/` folders. **Never** edit sources during analysis.

## Required rules in every analysis file

- Every claim labeled `Confirmed` / `Inference` / `Unknown`. See `../shared/references/evidence-rules.md`.
- Every significant finding in the five-field format. See `../shared/templates/finding-format.md`.
- A Sources (provenance) table with one row per analyzed artifact — see the per-program template in `../skills/documentation-generation/templates/`.
- A `Required next:` block if anything is missing. See `../shared/templates/required-next-format.md`.
- A one-line Version history entry each time the file is updated.

## Writing style

- Compact bullet lists; tables only when they improve clarity.
- No restated request, no generic introductions or conclusions.
- No duplicated findings across sections.
- No sample code or alternative solutions unless asked.
- Shorter never means omitting a critical risk, uncertainty, or missing artifact.

## Chat answers

- Start with the output root path on the first line.
- Then: summary (1–4 lines), mode, files written, counts (not full lists), overall confidence, `Required next:` with Blocking entries in full.
- **Do not** restate what was written to files. Impact lists, reviewed-artifact lists, and areas for future review live in the files only.

See also:
- `../shared/references/evidence-rules.md`
- `../shared/references/no-fabrication.md`
- `../shared/templates/finding-format.md`
- `../shared/templates/required-next-format.md`
