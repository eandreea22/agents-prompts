# DB2 checklist

Shared checklist for embedded SQL in COBOL. Read when the source contains `EXEC SQL`, `DECLARE ... CURSOR`, `SQLCODE`, or a DCLGEN (`EXEC SQL DECLARE ... TABLE`).

## Check when present

- **Terminator:** every statement ends with `END-EXEC`. Unterminated SQL in source would have been rejected by the precompiler; flag the source copy as suspect.
- **SQLCODE check** after every `EXEC SQL` call. Values the application typically handles:
  - `0`: success.
  - `+100`: no row found (`SELECT ... INTO` with no match, or `FETCH` past the end).
  - `-803`: duplicate key.
  - `-805`: plan or package out of date.
  - `-818`: plan/program timestamp mismatch.
  - `-911` / `-913`: deadlock or timeout; DB2 rolls back.
  - Other negatives: treat as error.
- **Cursor pattern:** `DECLARE ... CURSOR` (with or without `WITH HOLD`), `OPEN`, `FETCH` in a loop until `+100`, `CLOSE`. Each verb needs its own SQLCODE check.
- **Unit of work:** `COMMIT` / `ROLLBACK` boundaries. Under CICS, syncpoints commit SQL implicitly.
- **DCLGEN:** if the program includes a DCLGEN (`COPY` or `EXEC SQL INCLUDE`), link it to the table it declares.
- **Operations:** SELECT or cursor FETCH = read; INSERT, UPDATE, DELETE = write. Record the table or view and the paragraph.

## Do not claim without evidence

- Never invent SQLCODE values beyond what the source checks; record only the values it tests.
- Never claim handling of a condition that is not in the code.
- Table columns, keys, and indexes are Unknown unless the DDL or DCLGEN is in the workspace.
- `SQLCA`, `SQLDA`, and `DSNTIAR` are system-supplied: document from standard behavior, never request them.

## Finding example

```text
Finding: ZZPROG1 does not check SQLCODE after the INSERT in 2200-SAVE-CUST; a -803 (duplicate key) is silently ignored.
Evidence:
  DB2: CUSTOMER
  Accessed by: ZZPROG1 / 2200-SAVE-CUST
  Operation: INSERT
  Evidence: "EXEC SQL INSERT INTO CUSTOMER (...) VALUES (...) END-EXEC." (src:187)
Impact: direct - silent duplicate-key failures.
Confidence: Confirmed (90) - code read; no SQLCODE test after the INSERT.
Recommendation: add an SQLCODE check branching to 9000-ERROR on non-zero. Not validated in the current environment.
```

## Cite as

Use the DB2 reference block in `shared/templates/finding-format.md`.
