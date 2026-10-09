---
name: generate-documentation
description: Produce or update an analysis-index.md and its sibling files from evidence already gathered or from a fresh walk. Thin wrapper that activates the orchestrator with documentation-generation as entry.
argument-hint: Subject to document (program, job, change id) or path to an analysis to update
agent: orchestrator
tools: ['read', 'search', 'edit', 'todo']
---

Produce or update analysis documentation. Routes to the orchestrator in `copilot-skills-lab/.github/agents/orchestrator.agent.md`.

Two modes:
- **Fresh** — the subject has no existing analysis. Entry skill is `cobol-analysis` or `jcl-analysis` (orchestrator picks by content), with `documentation-generation` as the terminal step.
- **Update** — an existing `analysis-index.md` matches the subject. Entry skill is `documentation-generation`; it loads the existing file as a hypothesis, re-validates with the content skills as needed, and writes updates in place.

## Input

- Subject is the text after `/generate-documentation`: a program id, a job name, a change id, or a path to an existing `analysis-index.md`.
- If empty, ask one question: what to document.

## Flow (fresh mode)

1. Orchestrator detects content markers.
2. `cobol-analysis` (or `jcl-analysis`) activates. Executes its full workflow.
3. Escalations as needed (copybook-analysis, impact-analysis).
4. `documentation-generation` activates with the full evidence package.
5. Writes files, registers each in the index, appends version-history entry, renders chat answer.

## Flow (update mode)

1. Orchestrator detects a matching `analysis-index.md`.
2. `documentation-generation` activates in update mode.
3. Loads the existing index + file set.
4. Re-validates each conclusion against current sources (treats earlier analysis as hypothesis per `shared/references/evidence-rules.md`).
5. Reclassifies conclusions as still confirmed / partly confirmed / changed / unsupported / obsolete.
6. Updates files in place; appends version-history entry.

## Final answer

Start with the output root path. Then:

1. **Documented** (fresh) or **Revalidated** (update): the subject + scope + mode.
2. **Files written:** created or updated files.
3. (Update only) **Results:** counts of still confirmed / partly confirmed / changed / unsupported / obsolete conclusions.
4. **Overall confidence:** label and 0-100 score with justification; for update mode, show previous and current.
5. **`Required next:`** full format, Blocking first.

Full per-artifact details live in the files; do not restate in chat.
