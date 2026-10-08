---
description: 'Embedded SQL and DB2 review checklist (tables and operations, host variables, SQLCODE and NULL handling, cursors, commit, locking, restart). Read when an artifact contains EXEC SQL or DB2 DDL or DCLGEN, raw or converted.'
applyTo: '**/*.sql,**/*.ddl,**/*.dclgen,**/*.sql.md,**/*.ddl.md,**/*.dclgen.md,**/db2/**/*.md,**/*.ddl/*,**/*.dclgen/*'
---

# DB2 checklist

## Check when present

- Objects: each table or view with its operation (SELECT, INSERT, UPDATE, DELETE), the paragraph that issues it, and `INCLUDE` members (SQLCA, DCLGENs).
- Host variables: definitions versus DB2 column types and lengths (from DCLGEN or DDL), and NULL indicator variables.
- SQLCODE handling after each statement: 0, +100 (NOT FOUND), -803 (duplicate row), -911/-913 (deadlock or timeout), other negative codes, and SQLSTATE if used. Record what the program does in each case.
- Cursors: DECLARE, OPEN, FETCH loop and end condition, CLOSE, `WITH HOLD`, and `FOR UPDATE`.
- Unit of work: COMMIT and ROLLBACK points, commit frequency, and what happens to committed work on restart.
- Locking and isolation: isolation level or `WITH UR`/`WITH CS`, `LOCK TABLE`, and contention with other programs on the same tables.
- Dynamic SQL (`PREPARE`, `EXECUTE IMMEDIATE`): record the statement source; table names may not be visible.
- Access paths, indexes, predicates, and joins: review only as an area that needs EXPLAIN or measurement.
- Request when missing: DCLGEN or DDL for each table, the bind package or plan details if relevant, and other programs that update the same tables.

## Do not claim without evidence

- Do not claim an index will be used without an EXPLAIN result or a documented access path.
- Do not claim SQL performance will improve without measurements; for an index or SQL rewrite, state the expected benefit, trade-offs, and required validation (EXPLAIN or measurement).
- Do not infer column types, lengths, or nullability without DCLGEN, DDL, or catalog information.
- Do not state the effective isolation level or commit behavior from the program alone when bind options are not visible.

## Cite as

Use the DB2 reference block in [traceability](traceability.instructions.md).
