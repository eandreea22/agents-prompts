---
name: copybook-analysis
description: Analyze a COBOL copybook — its record layouts, levels, data types — and track which programs depend on it. Activated by cobol-analysis when a copybook needs layout inspection.
triggers: COPY <name>, record layouts with 01/05/… levels and PIC clauses, a .cpy file
---

# Skill: copybook-analysis

## Purpose

Analyze a single COBOL copybook: enumerate its 01-level records and subordinate fields, note data types and sizes, flag REDEFINES and OCCURS … DEPENDING ON, and track which programs include this copybook. Does not analyze dependent programs beyond listing their names. Does not generalize to copybook *conventions* — only the specific copybook under analysis.

## Trigger conditions

Activate when any of these is true:
- `cobol-analysis` encounters a `COPY` reference whose layout matters to the current task and the referenced copybook has no prior analysis file.
- The user explicitly requests copybook analysis (`/analyze-program ZZCUST01` with ZZCUST01 being a copybook).
- `impact-analysis` needs to know which programs would be affected by a copybook change.

## Execution steps

1. **Locate the copybook source.** Find the raw file by name (`.cpy` extension or extensionless Zowe member). If not found, write no file and return `Required next:` naming the member.
2. **Read the full source.**
3. **Load `references/layout-rules.md`** to apply layout conventions.
4. **Enumerate records:**
   - Each 01-level definition is a record.
   - Subordinate fields (05, 10, …) with PIC clauses.
   - Standalone 77 items.
   - 88 condition names and their enumerated values.
5. **Flag risky constructs:**
   - REDEFINES — note the overlaid field and the overlay layout; both must be the same byte size.
   - OCCURS … DEPENDING ON — note the depending field.
   - COMP-3 and COMP fields — note the byte widths implied by the PIC.
6. **Track dependents.** Load `references/dependent-tracking.md`. Search the workspace for programs that reference this copybook (`COPY <name>` or similar). List them. Note that the workspace is partial — dependents outside it are unknown.
7. **Escalate to `documentation-generation`** to write `programs/<MEMBER>.md` (copybook variant) using `templates/copybook-doc.template.md`.

## Human checkpoints

- None mid-run. Checkpoints inherited from the entry prompt and from parent skills.

## References

- `references/layout-rules.md` — layout and sizing conventions.
- `references/dependent-tracking.md` — how to search for and cite dependents.
- `../../shared/references/evidence-rules.md`
- `../../shared/references/no-fabrication.md`
- `../../shared/templates/finding-format.md`
- `../../shared/templates/required-next-format.md`

## Templates

- `templates/copybook-doc.template.md`

## Examples

- `examples/example-01-record-layout.md`

## Hard constraints

- Never invent field names, PIC clauses, or dependents.
- When citing dependents, say "found in the workspace" and state that external dependents are unknown.
- Never claim a copybook change is "safe" — list all dependents and recommend rebuild/retest.
