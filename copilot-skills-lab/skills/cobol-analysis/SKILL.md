---
name: cobol-analysis
description: Read a COBOL program's raw source, apply the COBOL review rules, map dependencies one level deep, and record evidence. Entry skill for /analyze-program when the subject is a COBOL program.
triggers: PROGRAM-ID, IDENTIFICATION DIVISION, PROCEDURE DIVISION, member of a .cbl/.cob file
---

# Skill: cobol-analysis

## Purpose

Analyze a single COBOL program: understand its purpose, map its dependencies one level deep (called programs, copybooks, DB2/VSAM/CICS/MQ interfaces), apply the COBOL review rules, record findings with evidence, and emit a structured per-program output. Does not analyze callers; does not recurse into child artifacts unless the request requires it. Escalates to sibling skills for cross-cutting concerns.

## Trigger conditions

Activate when any of these is true:
- The prompt names this skill as entry (`/analyze-program` with a COBOL subject).
- The orchestrator detects `PROGRAM-ID`, `IDENTIFICATION DIVISION`, or `PROCEDURE DIVISION` markers in the entry artifact.
- A parent skill (impact-analysis, documentation-generation) requests cobol-specific analysis of a program.

## Execution steps

1. **Locate the source.** Find the raw source file by name in the workspace (local `programs/` or Zowe folder with `[QUALIFIER]DATASET.NAME` display name). If not found, write no file and return `Required next:` naming the member.
2. **Read the full source.**
3. **Detect markers** and conditionally load references:
   - If `EXEC SQL` present, read `references/embedded-exec.md` (the SQL section).
   - If `EXEC CICS` present, read `references/embedded-exec.md` (the CICS section).
   - If MQ verbs (`MQOPEN`, `MQPUT`, `MQGET`, `MQCLOSE`) present, read `references/embedded-exec.md` (the MQ section).
   - If any `CALL` statement present, read `references/call-resolution.md`.
   - Default: read `references/cobol-rules.md`.
4. **Map one level of dependencies:**
   - Called programs (static + dynamic). Cite each.
   - Copybooks (via `COPY`). For each, check if an analysis file exists (`**/programs/<CBK>.md` or similar); if yes, offer reuse to the user per `../../shared/references/evidence-rules.md`; if no and the current task needs its layout, escalate to `copybook-analysis` with the copybook name.
   - DB2 objects named in `EXEC SQL`. Cite each table/view/cursor.
   - VSAM files via `SELECT` + `ASSIGN TO` and FD. Cite each.
   - CICS commands and resources named. Cite each.
   - MQ queues named or variable-held. Cite each.
   - Scope limit: do not expand transitively.
5. **Classify impact** for each dependency: `direct` (likely to change), `indirect` (affected via dependencies), `potential` (may be affected). Pair each with a reason and an evidence label.
6. **Record evidence** using the COBOL reference block from `../../shared/templates/finding-format.md`.
7. **Collect missing items** (copybooks not available, called programs not available, documentation not available) for `Required next:` per `../../shared/templates/required-next-format.md`.
8. **Escalate to documentation-generation** to write the output using `templates/program-doc.template.md`. Pass the program metadata, findings, dependency table, and `Required next:`.

## Human checkpoints

- Dependency reuse (step 4): if an existing analysis file is found for a referenced copybook or called program, batch-list candidates with path + `Last updated` + Overall confidence; ask the user per-candidate whether to reuse as `Inference` or re-read raw source. No other mid-run questions.

## References

- `references/cobol-rules.md` — the per-skill checklist.
- `references/call-resolution.md` — static vs. dynamic CALL handling, parameter passing.
- `references/embedded-exec.md` — DB2, CICS, MQ embedded-syntax handling.
- `../../shared/references/evidence-rules.md` — labeling contract.
- `../../shared/references/no-fabrication.md` — never-invent list.
- `../../shared/templates/finding-format.md` — finding block.
- `../../shared/templates/required-next-format.md` — missing-items block.

## Templates

- `templates/program-doc.template.md` — the per-program output template.

## Examples

- `examples/example-01-batch-program.md` — a concrete walkthrough.

## Hard constraints

- Never invent paragraph names, section names, SQLCODE values, file-status codes, abend codes, or line numbers.
- Never claim completeness of caller discovery; the workspace is a partial view.
- Never edit raw source during analysis.
- Every statement labeled per `evidence-rules.md`.
