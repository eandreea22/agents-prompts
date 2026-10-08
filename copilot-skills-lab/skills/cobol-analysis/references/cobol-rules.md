# cobol-analysis — skill reference: COBOL review checklist

Checklist the skill applies when analyzing a COBOL program. Loaded by default when `cobol-analysis` activates.

For a repository-wide summary (used by other skills), see `../../../references/cobol-rules.md`. The content here is more operational: what to look for and how to cite it.

## Identification

- **Program ID** — cite from the source, not from the file name.
- **Author / date / status** — if present in `IDENTIFICATION DIVISION`, record them in the per-program file's Purpose.
- **Entry points** — look for `ENTRY '<name>'` beyond `PROCEDURE DIVISION USING`. Each entry is a callable.

## Data definitions

- **01 levels** — record definitions in Working-Storage or File Section. Note each named layout.
- **Numeric fields** — note `COMP` / `COMP-3` / `DISPLAY` and signed/unsigned. Mismatches cause `S0C7`.
- **OCCURS … DEPENDING ON** — note the depending field and whether it is validated before use.
- **REDEFINES** — a storage overlay. Note the overlaid field and the differing layouts.
- **88 levels** — condition names. Record the enumerated values.

## Copybooks

- `COPY <name>` — note each copybook. If `REPLACING` is used, note the substitutions.
- A copybook may define record layouts, paragraphs, or constants. The scope matters for impact.
- If the referenced copybook is not available, add a Non-blocking `Required next:` for its retrieval unless the current analysis depends on its content (then Blocking).

## Control flow

- Note the main loop or driver paragraph.
- List `PERFORM` targets. `PERFORM THRU` ranges include everything between the two paragraph labels.
- `GO TO` targets — document each if present.
- `STOP RUN` and `GOBACK` placement.

## Calls

- See `call-resolution.md` for static vs. dynamic CALL handling.
- For each CALL, note the target and the parameters passed. Classify the called program's impact.

## File handling

- For each `SELECT`, note the DD name and the organization (`ORGANIZATION IS SEQUENTIAL | INDEXED | RELATIVE`).
- For each file-handling verb (`OPEN`, `READ`, `WRITE`, `REWRITE`, `DELETE`, `CLOSE`), check for a status check immediately after.
- Missing status checks are a common defect — record as a finding with `Impact: direct — unchecked file I/O can mask failures`.

## Embedded languages

- `EXEC SQL` → see `embedded-exec.md` SQL section.
- `EXEC CICS` → see `embedded-exec.md` CICS section.
- MQ verbs → see `embedded-exec.md` MQ section.

## Error handling

- Where are errors routed? Named error paragraph? Common exit?
- Does the program `GOBACK` with a non-zero return code? What are the possible values?
- Is `WORKING-STORAGE` reset on reentry (common in CICS pseudo-conversational programs)?

## Cite as

Use the COBOL reference block for every citation:

```text
Source: <file read>              (COBOL)
Paragraph: <name>                (or Section:, Division:)
Line: src:<n>
Evidence: "<quoted statement>"
```

Line number is included only when visible in the file read. If the agent only has a Markdown copy of the source, use `md:<n>` and mark the finding `Original not checked - To be confirmed`.

## Do not claim

- SQLCODE value a program returns without seeing the test in the code.
- File-status outcome without the status check in the code.
- Abend code without a system-published cause.
- Caller completeness. State: "callers outside the workspace are not analyzed."

See also:
- `call-resolution.md`
- `embedded-exec.md`
- `../templates/program-doc.template.md`
- `../../../shared/references/evidence-rules.md`
