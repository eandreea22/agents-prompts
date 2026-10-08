# COBOL review rules

Repository-wide reference. Short summary of COBOL review conventions, used across skills and skills' references.

For the production checklist, see `../../simple-agents/instructions/cobol.instructions.md`. For skill-local detail, see `../skills/cobol-analysis/references/`.

## Program structure

- **Divisions:** `IDENTIFICATION` (name, author, metadata), `ENVIRONMENT` (file-control, config), `DATA` (file section, working-storage, linkage), `PROCEDURE` (the executable logic).
- **PROGRAM-ID** must match the member name in most shops but not always. Cite it from the source; do not assume from the file name.
- **ENTRY** statements provide alternate entry points. Treat each as its own callable.

## Data definitions

- **Levels:** `01` for record, `05` / `10` / … for subordinate fields. `77` for standalone working-storage items. `88` for conditional names.
- **PIC** clause defines picture: `X` character, `9` numeric, `A` alphabetic. `S9(9)` is a signed 9-digit integer; `V99` places a decimal point.
- **USAGE:** `DISPLAY` (default, character), `COMP` / `COMP-3` / `COMP-4` (binary / packed-decimal / native). Numeric field misalignment causes `S0C7` abends.
- **OCCURS** defines tables (arrays). Depending on `DEPENDING ON` for variable-length tables.
- **REDEFINES** overlays a storage area with a different layout. Common and risky.

## Copybooks

- **COPY `<name>`** includes a copybook at that point in the program.
- **Replacing** clause substitutes tokens: `COPY X REPLACING ==:X:== BY ==Y==`. Used to adapt a shared copybook per caller.
- A **changed copybook** affects every program that uses it. Rebuild/retest is required.
- Verify that programs using the same copybook agree on its version.

## Control flow

- **PERFORM `<para>`** executes a paragraph and returns. `PERFORM THRU` executes a range.
- **PERFORM VARYING** is a counted loop. `PERFORM UNTIL` is a conditional loop.
- **GOTO** is permitted but discouraged. Rare in modern code.
- **STOP RUN** terminates the program (batch); `EXIT PROGRAM` returns to the caller.

## Calls

- **Static CALL** `CALL 'LITNAME'` — resolved at link-edit; target is a specific module.
- **Dynamic CALL** `CALL variable` — resolved at run time; target may vary. Harder to analyze.
- **BY REFERENCE** (default) / **BY VALUE** / **BY CONTENT** describe parameter passing.
- **USING linkage-item** connects the caller's data to the callee's `LINKAGE SECTION`.

## File handling

- **OPEN** `INPUT` / `OUTPUT` / `I-O` / `EXTEND`. **READ**, **WRITE**, **REWRITE**, **DELETE**, **CLOSE**.
- Every file I/O has a **file-status** field, checked after each operation. Common statuses: `00` success, `10` end of file, `23` record not found, `35` file not found.
- An unchecked file-status is a common defect.

## Embedded languages

- **EXEC SQL** — DB2 SQL. Terminates with `END-EXEC`. SQLCODE must be checked after each call.
- **EXEC CICS** — CICS commands. `RESP` and `RESP2` should be checked.
- **MQ calls** — procedural: `MQCONN`, `MQOPEN`, `MQPUT`, `MQGET`, `MQCLOSE`. Each returns a reason code in a work field.

See the respective skill references:
- `../skills/cobol-analysis/references/call-resolution.md`
- `../skills/cobol-analysis/references/embedded-exec.md`
- `../skills/copybook-analysis/references/layout-rules.md`

## Common defects to look for

- Missing SQLCODE check after `EXEC SQL`.
- Missing file-status check after `READ` / `WRITE`.
- Mismatched COMP-3 fields in arithmetic (`S0C7` risk).
- OCCURS … DEPENDING ON without validating the depending field.
- REDEFINES overlays with mismatched sizes.
- `GOBACK` vs `STOP RUN` confusion (returning vs. terminating).
- Hard-coded dataset or dates.

See also:
- `../shared/references/evidence-rules.md` — labeling every finding.
- `../shared/references/no-fabrication.md` — do not invent SQLCODE values, file-status codes, or abend codes without the source.
