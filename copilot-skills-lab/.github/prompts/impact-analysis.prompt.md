---
name: impact-analysis
description: Classify artifacts direct/indirect/potential for a proposed change and build the traceability chain. Activates the orchestrator with impact-analysis as entry.
argument-hint: Change description, change id, or named artifact under change
agent: orchestrator
tools: ['read', 'search', 'edit', 'todo']
---

Classify impact for the change named by the user. Routes to the orchestrator in `copilot-skills-lab/.github/agents/orchestrator.agent.md`, which activates `impact-analysis` as the entry skill.

## Input

- Subject is the text after `/impact-analysis`: a change description, a change id, an entry artifact, or a prior-analysis path.
- If empty, ask one question: what change to assess.

## Flow

1. Orchestrator reads the request.
2. `impact-analysis` activates.
3. Entry skill discovers direct dependencies (via `cobol-analysis` / `jcl-analysis` / `copybook-analysis` escalations as needed).
4. Classifies each artifact as `direct` / `indirect` / `potential` with reason and label.
5. Builds the traceability chain.
6. Escalates to `documentation-generation` to write output (`analysis-index.md` + `impact.md` if the section would exceed ~80 lines + `traceability.md` if the chain has more than ~10 rows).

## Final answer

Start with the output root path. Then, in this order:

1. **Analyzed:** objective and scope in two to four lines.
2. **Mode:** full or partial, with the reason.
3. **Files written:** created or updated files.
4. **Impact:** counts in one line — `N direct, M indirect, K potential (details in analysis-index.md)`.
5. **Conflicts:** count or "None found" (details in `analysis-index.md`).
6. **Overall confidence:** label and 0-100 score with a one-line justification.
7. **`Required next:`** full format, Blocking first.

Full per-artifact classification, reviewed-artifact list, and areas for future review live in the files; do not restate them in chat.
