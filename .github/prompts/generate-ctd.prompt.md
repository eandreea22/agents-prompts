---
name: generate-ctd
description: Write a CTD, the technical design document for a development, as ctd.md, from evidence the read-only analysis skills established.
argument-hint: Development to describe (program, copybook, job, change id) or path to an existing analysis-index.md [in depth: <MEMBER>] [lang: en|fr]
agent: orchestrator
tools: ['read', 'search', 'edit', 'todo']
---

Write the CTD with the [documentation-generation](../skills/documentation-generation/SKILL.md) skill, as `Set type: ctd`.

Writes files: yes

## Input

- Subject is the text after `/generate-ctd`: a development, a program id, copybook, job name, change id, or a path to an existing `analysis-index.md`.
- If empty, ask one question: which development the CTD covers.
- A trailing `in depth: <MEMBER>`, repeatable, names the artifacts whose subsection is expanded. It is not part of the subject.
- A trailing `lang: en|fr`, or a `Task language:` statement, sets the task language; default English, and when an analysis set already exists its recorded `Language:` field wins unless the user restates it. It is not part of the subject. Section headings follow the task language per `.github/skills/documentation-generation/references/ctd-rules.md`.

## Pipeline (declared)

1. Establish the subject and scope: the programs, copybooks, jobs and files the development touches, and the output root. Ask one question when the scope is ambiguous. Reuse an existing analysis set when one matches; do not re-gather what it already establishes.
2. Gather the missing evidence with the matching read-only skill, one skill per artifact or question:
   - COBOL program: `.github/skills/cobol-analysis/SKILL.md`
   - Copybook or DCLGEN: `.github/skills/copybook-analysis/SKILL.md`
   - JCL job or PROC: `.github/skills/jcl-analysis/SKILL.md`
   - Change scope or "who uses X": `.github/skills/impact-analysis/SKILL.md`
3. Run `.github/skills/documentation-generation/SKILL.md` with that evidence to write `ctd.md` per `.github/skills/documentation-generation/templates/ctd.template.md` and `.github/skills/documentation-generation/references/ctd-rules.md`, and register it in the index.
4. The CTD produces no new findings; it renders only what the skills established. A short entry per artifact in scope is the default, expanded only for the artifacts the user named.

## Final answer

Start with the output root path. Then:

1. **Documented:** the development, its scope, and the artifacts in scope.
2. **Files written:** `ctd.md`, plus every index or sibling file updated.
3. **Sections:** the sections rendered, and any section omitted for lack of evidence.
4. **Expanded:** the artifacts given depth, or `None requested`.
5. **Overall confidence:** label and 0-100 score with a one-line justification.
6. **`Required next:`** per `shared/templates/required-next-format.md`, Blocking first.

Per-artifact detail stays in the analysis files.
