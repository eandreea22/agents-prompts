---
name: copybook-analysis
description: "Use when the subject is one copybook or DCLGEN (01/05 levels with PIC and no PROCEDURE DIVISION, or EXEC SQL DECLARE TABLE): record layout, offsets and byte sizes, COMP/COMP-3, REDEFINES, OCCURS DEPENDING ON, 88-levels, nested COPY. Read-only; answers in chat. Do not use for a program (use cobol-analysis), for which programs include it or what a layout change breaks (use impact-analysis), or for writing copybooks/<MEMBER>.md (use documentation-generation), or for a test plan, test cases or test data (use test-planning)."
---

# Skill: copybook-analysis

## Purpose

Explain one copybook or DCLGEN from its raw source: records, fields, offsets, byte sizes, data types, risky constructs, and nested COPY statements.
Read-only: answers in chat and never creates, edits, or deletes files. Which programs include it belongs to impact-analysis.

## Inputs

Locate and read inputs per `shared/references/workspace-inputs.md` (raw source first, Zowe display names, search coverage).

## Steps

1. **Locate the source.** Find the copybook by member name (`.cpy` or extensionless Zowe member). If it is not found, stop and return `Required next:` naming the member per `shared/templates/required-next-format.md`.
2. **Read the full source.** Confirm it is a copybook or DCLGEN (no PROCEDURE DIVISION). If it is a program, say so and suggest cobol-analysis.
3. **Read `.github/skills/copybook-analysis/references/layout-rules.md`** and apply it.
4. **Enumerate records:** each 01-level record, subordinate fields with level, PIC, usage, offset, and byte size; 66 and 77 items; 88 condition names with values. Give the record total only when every field size is derivable.
5. **DCLGEN:** if `EXEC SQL DECLARE ... TABLE` is present, list the declared columns and the host-variable structure, and read `shared/checklists/db2.md`.
6. **Flag risky constructs:** REDEFINES (overlay and size), OCCURS DEPENDING ON (depending field), COMP and COMP-3 widths, FILLER and reserved areas with unknown semantics.
7. **Nested COPY.** If the copybook contains `COPY` (with or without `REPLACING`), list each nested member per the "Forward edges" section of `shared/references/dependency-search.md`. Read it if present; otherwise add it to `Required next:`. Do not search for programs that include this copybook.
8. **Record findings** in the format of `shared/templates/finding-format.md` (Copybook reference block), labeled per `shared/references/evidence-rules.md`.

## Stop and ask points

- Step 1: subject not found in the workspace. Stop; return `Required next:` only.
- Step 2: subject is not a copybook or DCLGEN. Stop and suggest the matching skill.
- More than one member matches the name (for example local and Zowe copies). Ask which one to analyze.

## Output

Chat only, in this order:

1. **Copybook:** member name, kind (record layout, DCLGEN, constants), source read.
2. **Purpose:** short summary with evidence label.
3. **Layout:** one table per 01-level record (field, level, PIC, usage, offset, bytes, label), then the record total or `To be confirmed`.
4. **88-levels and risky constructs.**
5. **Nested COPY:** members and their status, or `None`.
6. **Findings:** each in the finding format.
7. **Confidence:** overall label and 0-100 score with a one-line reason.
8. **Required next:** missing items, or `None`.

Last line: `Suggested next: <skill> - <reason>`. Typical choices: `impact-analysis` for which programs include it or what a layout change breaks, `documentation-generation` to write `copybooks/<MEMBER>.md`.

## References

Read on demand only:

- `.github/skills/copybook-analysis/references/layout-rules.md` - levels, PIC sizing, REDEFINES, OCCURS, 88-levels.
- `shared/references/dependency-search.md` - "Forward edges" section (nested COPY, COPY REPLACING).
- `shared/checklists/db2.md` - DCLGEN and host variables.
- `shared/references/workspace-inputs.md` - where inputs live and how to read them.
- `shared/references/evidence-rules.md` - labels and confidence scores.
- `shared/references/no-fabrication.md` - never-invent list.
- `shared/templates/finding-format.md` - finding block.
- `shared/templates/required-next-format.md` - missing-items block.
- `.github/skills/copybook-analysis/examples/example-01-record-layout.md` - worked example.

## Hard constraints

- Read-only: never create, edit, or delete files, including raw source.
- Never invent field names, PIC clauses, offsets, sizes, or column definitions.
- Never list including programs or call a layout change "safe"; that is impact-analysis.
- Never run another skill automatically; end with `Suggested next:`.
- Every statement carries a label per `shared/references/evidence-rules.md`.
