---
name: impact-analysis
description: Classify artifacts direct, indirect or potential for a proposed change, build the traceability chain, and write the impact files.
argument-hint: Change description, change id, or named artifact under change [lang: en|fr]
agent: orchestrator
tools: ['read', 'search', 'edit', 'todo']
---

Classify the impact of the change named by the user with the [impact-analysis](../skills/impact-analysis/SKILL.md) skill, then write the results.

Writes files: yes (through `.github/skills/documentation-generation/SKILL.md` only)

## Input

- Subject is the text after `/impact-analysis`: a change description, a change id, an entry artifact, or a prior-analysis path.
- If empty, ask one question: what change to assess.
- A trailing `lang: en|fr`, or a `Task language:` statement, sets the task language; default English. It is not part of the subject.

## Pipeline (declared)

1. Run `.github/skills/impact-analysis/SKILL.md`: find direct dependencies and reverse lookups, classify each artifact `direct`, `indirect` or `potential` with reason and label, and build the traceability chain.
2. Then run `.github/skills/documentation-generation/SKILL.md` with that evidence to write `analysis-index.md`, plus `impact.md` and `traceability.md` when its output structure requires them.
3. Do not run other skills unprompted; name them under `Suggested next:`.

## Final answer

Start with the output root path. Then, in this order:

1. **Analyzed:** objective and scope in two to four lines.
2. **Mode:** full or partial, with the reason.
3. **Files written:** created or updated files.
4. **Impact:** one line, `N direct, M indirect, K potential (details in analysis-index.md)`.
5. **Conflicts:** count or `None found`.
6. **Overall confidence:** label and 0-100 score with a one-line justification.
7. **`Required next:`** per `shared/templates/required-next-format.md`, Blocking first.

Per-artifact classification and reviewed-artifact lists stay in the files.
