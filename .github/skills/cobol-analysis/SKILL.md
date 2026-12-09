---
name: cobol-analysis
description: "Use when the user asks what one COBOL program does or wants it reviewed (IDENTIFICATION DIVISION, PROGRAM-ID, PROCEDURE DIVISION): purpose, control flow, paragraphs, its own CALL and COPY statements, embedded DB2 SQL, CICS, MQ, VSAM file handling, error handling, review findings. Read-only; answers in chat. Do not use for a copybook or DCLGEN (use copybook-analysis), a JCL job or PROC (use jcl-analysis), callers, users or the effect of a change (use impact-analysis), or writing documentation files (use documentation-generation), or for a test plan, test cases or test data (use test-planning)."
---

# Skill: cobol-analysis

## Purpose

Explain and review one COBOL program from its raw source: purpose, control flow, its own forward dependencies one level deep, embedded DB2/CICS/MQ, file handling, error handling, and findings with evidence.
Read-only: answers in chat and never creates, edits, or deletes files. Callers and change impact belong to impact-analysis.

## Inputs

Locate and read inputs per `shared/references/workspace-inputs.md` (raw source first, Zowe display names, search coverage).

## Steps

1. **Locate the source.** Find the program by member name. If it is not found, stop and return `Required next:` naming the member per `shared/templates/required-next-format.md`.
2. **Read the full source.** Confirm it is a program (PROGRAM-ID and PROCEDURE DIVISION). If it is a copybook or DCLGEN, say so and suggest copybook-analysis.
3. **Read `.github/skills/cobol-analysis/references/cobol-rules.md`** and apply it.
4. **Load references by marker:**
   - If `EXEC SQL` is present, read `shared/checklists/db2.md`.
   - If `EXEC CICS` is present, read `shared/checklists/cics.md`.
   - If MQ calls (`MQOPEN`, `MQPUT`, `MQPUT1`, `MQGET`, `MQCLOSE`) are present, read `shared/checklists/mq.md`.
   - If `SELECT ... ASSIGN TO` or `ORGANIZATION IS INDEXED | RELATIVE` (VSAM) is present, read `shared/checklists/vsam.md`.
   - If any `CALL` is present, read `.github/skills/cobol-analysis/references/call-resolution.md`.
5. **Map forward dependencies one level deep** per the "Forward edges" section of `shared/references/dependency-search.md`: called programs (static and dynamic), copybooks (`COPY`, `EXEC SQL INCLUDE`), DB2 tables and cursors, files (DD name from `ASSIGN`), CICS resources, MQ queues. Cite each. Do not expand transitively.
6. **Reuse check for copybooks and called programs.** If an analysis file exists (`copybooks/<CBK>.md` for a copybook, `programs/<MEMBER>.md` for a called program), list the candidates with path, `Last updated`, and overall confidence, and ask whether to reuse each as `Inference` or re-read the raw source. If a copybook layout matters and none exists, read the raw copybook or suggest copybook-analysis.
7. **Record findings** in the format of `shared/templates/finding-format.md` (COBOL reference block), labeled per `shared/references/evidence-rules.md`.
8. **Collect missing items** (copybooks, called programs, DDL, documents) for `Required next:` per `shared/templates/required-next-format.md`.

## Stop and ask points

- Step 1: subject not found in the workspace. Stop; return `Required next:` only.
- Step 2: subject is not a COBOL program. Stop and suggest the matching skill.
- Step 6: existing analysis files found. Ask once, per candidate, before reusing.
- More than one member matches the name (for example local and Zowe copies). Ask which one to analyze.

## Output

Chat only, in this order:

1. **Program:** member name, type (batch, CICS online, subprogram), source read and coverage.
2. **Purpose:** short summary with evidence label.
3. **Control flow:** driver paragraph, main PERFORM structure, exits (`GOBACK`, `STOP RUN`).
4. **Dependencies:** table of forward edges (artifact, type, where used, status, label).
5. **Findings:** each in the finding format.
6. **Confidence:** overall label and 0-100 score with a one-line reason.
7. **Required next:** missing items, or `None`.

Last line: `Suggested next: <skill> - <reason>`. Typical choices: `copybook-analysis` for a layout that matters, `impact-analysis` for callers or change effect, `documentation-generation` to write `programs/<MEMBER>.md`.

## References

Read on demand only:

- `.github/skills/cobol-analysis/references/cobol-rules.md` - program review checklist.
- `.github/skills/cobol-analysis/references/call-resolution.md` - static and dynamic CALL handling.
- `shared/checklists/db2.md`, `shared/checklists/cics.md`, `shared/checklists/mq.md`, `shared/checklists/vsam.md` - by marker (step 4).
- `shared/references/dependency-search.md` - "Forward edges" section.
- `shared/references/workspace-inputs.md` - where inputs live and how to read them.
- `shared/references/evidence-rules.md` - labels and confidence scores.
- `shared/references/no-fabrication.md` - never-invent list.
- `shared/templates/finding-format.md` - finding block.
- `shared/templates/required-next-format.md` - missing-items block.
- `.github/skills/cobol-analysis/examples/example-01-batch-program.md` - worked example.

## Hard constraints

- Read-only: never create, edit, or delete files, including raw source.
- Never invent paragraph or section names, SQLCODE values, file-status codes, abend codes, return codes, or line numbers.
- Never claim caller completeness; callers are out of scope and the workspace is a partial view.
- Never run another skill automatically; end with `Suggested next:`.
- Every statement carries a label per `shared/references/evidence-rules.md`.
