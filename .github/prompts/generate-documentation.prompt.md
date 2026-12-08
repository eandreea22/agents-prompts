---
name: generate-documentation
description: Create or revalidate analysis files (analysis-index.md and its sibling files) for a program, copybook, job or change.
argument-hint: Subject to document (program, copybook, job, change id) or path to an existing analysis-index.md [lang: en|fr]
agent: orchestrator
tools: ['read', 'search', 'edit', 'todo']
---

Create or update analysis documentation with the [documentation-generation](../skills/documentation-generation/SKILL.md) skill.

Writes files: yes

## Input

- Subject is the text after `/generate-documentation`: a program id, copybook, job name, change id, or a path to an existing `analysis-index.md`.
- If empty, ask one question: what to document.
- A trailing `lang: en|fr`, or a `Task language:` statement, sets the task language; default English, and in update mode the recorded `Language:` field wins unless the user restates it. It is not part of the subject.

## Modes

- **Fresh:** no existing `analysis-index.md` matches the subject.
- **Update:** an existing `analysis-index.md` matches; treat it as a hypothesis per `shared/references/evidence-rules.md`.

## Pipeline (declared)

1. Gather or re-validate evidence with the matching content skill:
   - COBOL program: `.github/skills/cobol-analysis/SKILL.md`
   - Copybook or DCLGEN: `.github/skills/copybook-analysis/SKILL.md`
   - JCL job or PROC: `.github/skills/jcl-analysis/SKILL.md`
   - Change or "who uses X": `.github/skills/impact-analysis/SKILL.md`
2. Run `.github/skills/documentation-generation/SKILL.md` to write the files, register each in the index, and append a version-history entry.
3. In update mode, reclassify each earlier conclusion as still confirmed, partly confirmed, changed, unsupported or obsolete, and update files in place.

## Final answer

Start with the output root path. Then:

1. **Documented** (fresh) or **Revalidated** (update): subject, scope and mode.
2. **Files written:** created or updated files.
3. Update only: **Results:** counts per reclassification status.
4. **Overall confidence:** label and 0-100 score with justification; in update mode, previous and current.
5. **`Required next:`** per `shared/templates/required-next-format.md`, Blocking first.

Per-artifact detail stays in the files.
