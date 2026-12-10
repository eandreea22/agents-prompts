# Shared reference - edge types

The edge model: what a dependency edge is, the edge types, their statuses, and the row shape.
Read by `cobol-analysis`, `copybook-analysis` and `jcl-analysis` for the forward edges of one
artifact, and by `impact-analysis` for the statuses its rows carry. How to *search* for edges,
forward or reverse, and how to state coverage is in `shared/references/dependency-search.md`.

Extract the entry artifact's own edges (1 hop by default). Cite each edge with the file read and
`src:<n>` after checking that line.

## Forward edges

| Edge | Evidence in the source | To |
|---|---|---|
| EXEC-PGM | JCL `EXEC PGM=X` | program X (IKJEFT01, IDCAMS, SORT, IEBGENER, IEFBR14 are System; trace their control cards) |
| EXEC-PROC | JCL `EXEC X` or `EXEC PROC=X` | PROC member X; symbolics stay `Unknown - To be confirmed` unless their value is visible |
| RUN-PROGRAM | IKJEFT01 `SYSTSIN` with `DSN SYSTEM(..)` and `RUN PROGRAM(X) PLAN(..)` | program X |
| JCL-INCLUDE | JCL `INCLUDE MEMBER=X` (JCLLIB order if visible) | member X |
| COPY | COBOL `COPY X` | copybook X |
| COPY-REPLACING | `COPY X REPLACING ==A== BY ==B==` | copybook X; record the pattern |
| SQL-INCLUDE | `EXEC SQL INCLUDE X END-EXEC` | DCLGEN or copybook X (SQLCA, SQLDA are System) |
| CALL-static | `CALL 'X'` or `CALL "X"` | program X |
| CALL-dynamic | `CALL WS-VAR` | X only if a value is visible (`VALUE 'X'`, `MOVE 'X' TO WS-VAR`); otherwise Dynamic-unknown; record the variable and where it is set |
| CICS-LINK, XCTL, START | `EXEC CICS LINK PROGRAM(..)`, `XCTL PROGRAM(..)`, `START TRANSID(..)` | program or transaction; a variable target follows the CALL-dynamic rule |
| CICS-FILE | `EXEC CICS READ/WRITE/REWRITE/DELETE/STARTBR FILE(..)` | CICS file (definition Unknown unless provided) |
| DD<->SELECT | `SELECT F ASSIGN TO DDN` matched to `//DDN DD` in the step that runs the program | DD name, then its DSN |
| DSN-read, DSN-write | DD `DSN=` with `DISP=`: SHR read; NEW or MOD write; OLD by the program OPEN mode (INPUT read, OUTPUT/EXTEND write, I-O both), else Inference; GDG `(+1)` write, `(0)`/`(-1)` read; `&&name` temporary, passed between steps | dataset |
| TABLE-read, TABLE-write | `EXEC SQL` SELECT or cursor FETCH = read; INSERT, UPDATE, DELETE = write | table or view |
| QUEUE-put, QUEUE-get | MQOPEN object name with MQPUT/MQPUT1 or MQGET | queue (a variable name follows the CALL-dynamic rule) |

## Status per edge

- **Resolved:** a member edge (program, copybook, PROC, JCL member) whose source was found in the workspace; a TABLE, DSN, or QUEUE edge whose name is visible in the evidence. Missing DDL or catalog details for a Resolved table or dataset are Non-blocking unless the question asks about its columns or attributes.
- **Unresolved:** member name known, source not found.
- **System:** IBM-supplied (SQLCA, SQLDA, DSNTIAR, DFH*, CSQ*, IKJEFT01, IDCAMS, SORT, ...); never requested. See `shared/references/no-fabrication.md`.
- **Dynamic-unknown:** target name not visible.

## Copybooks

- One edge per `COPY`, `COPY ... REPLACING`, and `EXEC SQL INCLUDE`, with the division or section that includes it (`WORKING-STORAGE SECTION`, `LINKAGE SECTION`, `FILE SECTION`). One program may copy the same member several times, often with different `REPLACING`.
- With `REPLACING`, the program's field names are the replaced names; search the copybook for the original text (for example `:X:` or `CUST-`), not the replaced name. A layout change requires reviewing each substitution.
- Nested COPY: read a found copybook and add its own `COPY` statements as edges from the copybook; a missing nested member is Unresolved.
- Alternate inclusion syntax (`++INCLUDE X`, `-INC X`) counts as COPY when present.
- An unseen copybook's layout, field sizes, and 88-levels are `Unknown (not analyzed)`; never infer them from the name or usage.

## Datasets without a program match

A DD with no matching `SELECT ... ASSIGN` in the programs read (for example `AUDITOUT`) is `Unknown - may be opened by a called or unread program`; Non-blocking unless it is in scope.

## Expanding hops

Expand to the next hop only when the question needs it (for example "how is X run": job -> step -> PROC -> program; dataset flow: writer step -> DSN -> reader step). State the hop depth reached. Do not read a dependency in full only to list it.

## Row shape

```markdown
| From | Edge | To | Evidence (file, src:n) | Status | Label |
|---|---|---|---|---|---|
| ZZBILL01 | CALL-static | ZZRATE02 | programs/ZZBILL01.cbl, src:210 `CALL 'ZZRATE02'` | Unresolved | Confirmed (95) |
```

- The label rates the edge itself (the statement was read). A dynamic target resolved from one visible VALUE with no other MOVE on the path is Confirmed; otherwise Inference.
- In chat, show the edges that answer the question plus Unresolved, Dynamic-unknown, and System edges, counts per status, and the coverage line; show the full table only when asked.

## Hard constraint

Never resolve a dynamic target, symbolic, or variable resource name without a visible value; write `Unknown - To be confirmed`.
