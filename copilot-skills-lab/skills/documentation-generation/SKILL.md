---
name: documentation-generation
description: Produce analysis-index.md, per-program/per-job files, project-set files, and the chat answer. Terminal skill called by every other skill when it has evidence to write.
triggers: another skill has evidence to write; the /generate-documentation prompt
---

# Skill: documentation-generation

## Purpose

Produce analysis outputs from evidence collected by other skills: the `analysis-index.md`, per-program/per-job files, overflow files (`impact.md`, `traceability.md`), project-set files (`01`–`07`), and the chat answer. Applies the templates and the output-location rules. Owns the chat-vs-file separation.

Does not produce evidence. Does not classify impact. Those are the other skills' jobs.

## Trigger conditions

Activate when any of these is true:
- The prompt names this skill as entry (`/generate-documentation`).
- A parent skill (cobol-analysis, copybook-analysis, jcl-analysis, impact-analysis) has evidence to write.
- A re-run or revalidation needs to update an existing analysis file in place.

## Execution steps

1. **Receive the evidence package** from the parent skill: findings, classifications, provenance rows, missing items.
2. **Load `references/output-structure.md`** for file-creation rules and output-folder resolution.
3. **Resolve the output root:**
   - A path given by the user → use.
   - An existing matching `analysis-index.md` → update in place.
   - Fallback → `analysis/<slug>/`.
4. **Load `references/provenance.md`** to render the Sources table.
5. **Load `references/required-next-format.md`** to render `Required next:` precisely.
6. **Choose which files to write:**
   - Always: `analysis-index.md`.
   - Per directly impacted program analyzed in depth: `programs/<MEMBER>.md`.
   - Per job analyzed step by step: `jobs/<JOB>.md`.
   - `impact.md` if the impact section would exceed ~80 lines.
   - `traceability.md` if the chain has more than ~10 rows.
   - `implementation.md` only if the user asked for implementation implications.
   - `tasks.md` only if the user asked for a task breakdown.
   - `diagrams.md` only if a diagram is supported by evidence.
7. **Project set mode (`Set type: project` requested or detected):** write `01_overview.md` through `06_open_questions.md` using the project-set structure. `07_anomalies.md` only when an anomaly is being logged (not generated here; see `/log-anomaly` in the production design).
8. **Apply templates:**
   - `templates/analysis-index.template.md` for the index.
   - Each content skill owns its per-artifact template (program-doc, copybook-doc, job-doc, impact.template).
   - `templates/finding.template.md` for findings.
9. **Register every file created in the index** under Files written.
10. **Append a Version history entry** to the index.
11. **Produce the chat answer** per `references/output-structure.md`'s chat-answer rules: output root path, short summary, counts (not lists), overall confidence, `Required next:` with Blocking in full.
12. **Never** restate what was written to files. The chat is for action items and signals only.

## Human checkpoints

- None mid-run. Checkpoints inherited from parent skills and from the entry prompt.

## References

- `references/output-structure.md` — which files, where, under what conditions.
- `references/provenance.md` — the Sources table and the citation rules.
- `references/required-next-format.md` — the Required next format in detail.
- `../../shared/references/evidence-rules.md`
- `../../shared/references/no-fabrication.md`
- `../../shared/templates/finding-format.md`
- `../../shared/templates/required-next-format.md`

## Templates

- `templates/analysis-index.template.md` — the index template.
- `templates/finding.template.md` — the five-field finding block.

## Examples

- `examples/example-01-full-set.md` — a complete project set.

## Hard constraints

- Never write into `.github/` folders.
- Never edit source files during analysis.
- Never create empty or "N/A" files.
- Chat answer never restates what was written to files.
- Every file created is registered in the index.
- One Version history entry per run; never rewrite earlier entries.
