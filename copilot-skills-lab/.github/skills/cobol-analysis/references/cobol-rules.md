# cobol-analysis - reference: COBOL review checklist

Checklist applied to every COBOL program analyzed by `cobol-analysis`. Embedded DB2, CICS, MQ, and VSAM rules live in `shared/checklists/` and are read only when their marker is present.

## Identification

- **Program ID** - cite from the source, not from the file name.
- **Author / date / status** - if present in `IDENTIFICATION DIVISION`, record them in the purpose summary.
- **Entry points** - look for `ENTRY '<name>'` beyond `PROCEDURE DIVISION USING`. Each entry is a callable.
- **Program type** - batch, CICS online (`EXEC CICS`, `DFHCOMMAREA`), or subprogram (`LINKAGE SECTION` + `PROCEDURE DIVISION USING`). Label the type.

## Data definitions

- **01 levels** - record definitions in Working-Storage, Linkage, or File Section. Note each named layout.
- **Numeric fields** - note `COMP` / `COMP-3` / `DISPLAY` and signed/unsigned. Mismatches can cause `S0C7`.
- **OCCURS ... DEPENDING ON** - note the depending field and whether it is validated before use.
- **REDEFINES** - a storage overlay. Note the overlaid field and the differing layouts.
- **88 levels** - condition names. Record the enumerated values.
- Detailed layout sizing belongs to `copybook-analysis`; here record only what the program logic depends on.

## Copybooks

- `COPY <name>` - note each copybook and where it is included (division or section). If `REPLACING` is used, note the substitutions.
- A copybook may define record layouts, paragraphs, or constants. The scope matters for later impact analysis.
- If the referenced copybook is not available, add a Non-blocking `Required next:` item for its retrieval unless the current analysis depends on its content (then Blocking).

## Control flow

- Note the main loop or driver paragraph.
- List `PERFORM` targets. `PERFORM THRU` ranges include everything between the two paragraph labels.
- `GO TO` targets - document each if present.
- `STOP RUN` and `GOBACK` placement.

## Calls

- See `.github/skills/cobol-analysis/references/call-resolution.md` for static vs. dynamic CALL handling.
- For each CALL, note the target, the paragraph, and the parameters passed.

## File handling

- For each `SELECT`, note the DD name from `ASSIGN TO` and the organization (`SEQUENTIAL`, `INDEXED`, `RELATIVE`). For VSAM, apply `shared/checklists/vsam.md`.
- For each file-handling verb (`OPEN`, `READ`, `WRITE`, `REWRITE`, `DELETE`, `CLOSE`), check for a `FILE STATUS` test immediately after.
- A missing status check is a common defect: record it as a finding (unchecked file I/O can mask failures).

## Error handling

- Where are errors routed? Named error paragraph? Common exit?
- Does the program set `RETURN-CODE` or `GOBACK` with a non-zero value? List only values visible in the code.
- Is Working-Storage reset on reentry (common in CICS pseudo-conversational programs)?

## Citing

Use the COBOL reference block of `shared/templates/finding-format.md`. Include a line number only when it is visible in the file read.

## Do not claim

- An SQLCODE value the program returns without seeing the test in the code.
- A file-status outcome without the status check in the code.
- An abend code without a system-published cause.
- Caller completeness. State: "callers are not analyzed by this skill."
