---
name: analyze-program
description: Explain or review one COBOL program, copybook or JCL job in chat. Read-only.
argument-hint: Program, copybook or job name, or file path [lang: en|fr]
agent: orchestrator
tools: ['read', 'search', 'edit', 'todo']
---

Analyze the single artifact named by the user and answer in chat.

Writes files: no

## Input

- Subject is the text after `/analyze-program`: a program id, copybook, job name, or file path.
- If empty or it names more than one artifact, ask one question: which single artifact to analyze.
- A trailing `lang: en|fr`, or a `Task language:` statement, sets the task language; default English. It is not part of the subject.

## Flow

1. Locate the member in the workspace and identify its type by content markers.
2. Run exactly one content skill:
   - COBOL program: `.github/skills/cobol-analysis/SKILL.md`
   - Copybook or DCLGEN: `.github/skills/copybook-analysis/SKILL.md`
   - JCL job or PROC: `.github/skills/jcl-analysis/SKILL.md`
3. Do not create, edit or save any file. Do not run another skill unprompted.

## Final answer

1. **Analyzed:** the artifact, its type, and the file read.
2. The skill's chat output (purpose, flow, dependencies, findings), each item labeled.
3. **Confidence:** label and 0-100 score with a one-line justification.
4. **`Required next:`** per `shared/templates/required-next-format.md`, Blocking first.
5. `Suggested next:` from the skill. To save the analysis as files, suggest `/generate-documentation`.
