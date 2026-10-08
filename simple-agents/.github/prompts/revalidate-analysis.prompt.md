---
name: revalidate-analysis
description: Revalidate an earlier analysis in this workspace against the current sources, documents, and requirements, correct it (or, if it is not an analysis set, create a linked new set), and record what changed.
argument-hint: Path to analysis-index.md, or the subject to revalidate
agent: cobol-analyst
tools: ['read', 'search', 'edit', 'todo']
---

Revalidate an earlier analysis. Every conclusion in it is a hypothesis until the current sources confirm it. Follow the `cobol-analyst` agent: its Inputs, Workflow, Domain checklists, and Writing outputs sections apply here and are not repeated. Global evidence, label, and wording rules come from `copilot-instructions.md`.

## Input

- The subject is the text typed after `/revalidate-analysis`: a path to an `analysis-index.md`, a change id, or a program or job name. It may also say what changed (new source version, new document, changed requirement).
- If the text is empty, ask one question: which analysis to revalidate.

## Steps

1. **Locate the earlier analysis.** Use the given path, or search for `analysis-index.md` files and other analysis documents that match the subject. If several match, list them and ask. If none exists, say so and recommend `/analyze-change`. If the earlier analysis is not an `analysis-index.md` set, never overwrite it: create a new set as analysis-output defines, link the earlier document from its index, and revalidate its conclusions there.
2. **Read the analysis:** the index, then the files it lists (or the whole earlier document). Note its mode, overall confidence, sources table, and last version-history entry.
3. **Re-read the cited sources.** For each provenance row, locate the current file in the workspace. Compare retrieval dates and version markers with the recorded ones. Read the cited sections again, with checklists read by marker as the agent requires. A cited source that is no longer present is `Unknown`.
4. **Check for new inputs:** documents, requirements, or artifacts added since the last entry, and items from the previous `Required next:` that are now available.
5. **Classify each conclusion** (finding, impact entry, traceability link, per-program statement):
   - **Still confirmed:** the current source, JCL, copybook, or DDL supports it. Keep it unchanged.
   - **Partly confirmed:** the evidence supports only part of it. Keep the supported part, relabel the rest `Inference` or `Unknown`, and state what is missing.
   - **Changed:** the source now supports a different conclusion. Correct it and cite the new evidence. Code is authoritative for current behavior; a documentation conflict becomes an open question.
   - **Unsupported:** no current evidence supports it. Relabel it `Inference` or `Unknown` and state why.
   - **Obsolete:** the subject no longer applies (requirement withdrawn, artifact removed). Mark it obsolete with the reason; do not delete it silently.
6. **Re-check impact and mode.** Add newly impacted artifacts with reasons. Switch between full and partial mode if availability changed, and update the overall confidence.
   In a project set (`Set type: project`), also recheck the snippets in `03_implementation_plan.md` against the current source, and every open `Q-` and `ANO-` item; follow [project-output](../instructions/project-output.instructions.md).
7. **Collect** remaining and new missing items for `Required next:`.

## Outputs

Read [analysis-output](../instructions/analysis-output.instructions.md) and [traceability](../instructions/traceability.instructions.md) before writing.

- Update an existing `analysis-index.md` set in place (another format: write the new set from step 1). Preserve confirmed content; change only what the evidence justifies.
- In `analysis-index.md`: update the sources table, mode and status, findings, and `Required next:`; add a revalidation summary (counts of still confirmed, partly confirmed, changed, unsupported, and obsolete conclusions); append one version-history entry with the date, reason, files changed, and summary.
- Create a new file only when the analysis-output rules call for it (for example a newly impacted program analyzed in depth).

## Final answer

Start with the path of the revalidated set. Then:

1. **Inputs compared:** count of sources re-read; name only those whose version or date changed since the last entry (the rest live in the Sources table).
2. **Results:** counts of still confirmed, partly confirmed, changed, unsupported, and obsolete conclusions, and the most important changes.
3. **Files updated.**
4. **Overall confidence:** previous and current, each as label and 0-100 score, with a one-line justification.
5. **`Required next:`** in the full format from [traceability](../instructions/traceability.instructions.md), Blocking first. Omit it only when nothing is missing.
