# Shared reference - dependency search

How to find dependencies as typed, cited edges. Two sections: "Forward edges" (what one artifact uses; read by cobol-analysis, copybook-analysis, jcl-analysis) and "Reverse lookups" (who uses an artifact; owned by impact-analysis). Read-only guidance: it never writes files.

## Forward edges

Extract the entry artifact's own edges (1 hop by default). Cite each edge with the file read and `src:<n>` after checking that line.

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

### Status per edge

- **Resolved:** a member edge (program, copybook, PROC, JCL member) whose source was found in the workspace; a TABLE, DSN, or QUEUE edge whose name is visible in the evidence. Missing DDL or catalog details for a Resolved table or dataset are Non-blocking unless the question asks about its columns or attributes.
- **Unresolved:** member name known, source not found.
- **System:** IBM-supplied (SQLCA, SQLDA, DSNTIAR, DFH*, CSQ*, IKJEFT01, IDCAMS, SORT, ...); never requested. See `shared/references/no-fabrication.md`.
- **Dynamic-unknown:** target name not visible.

### Copybooks

- One edge per `COPY`, `COPY ... REPLACING`, and `EXEC SQL INCLUDE`, with the division or section that includes it (`WORKING-STORAGE SECTION`, `LINKAGE SECTION`, `FILE SECTION`). One program may copy the same member several times, often with different `REPLACING`.
- With `REPLACING`, the program's field names are the replaced names; search the copybook for the original text (for example `:X:` or `CUST-`), not the replaced name. A layout change requires reviewing each substitution.
- Nested COPY: read a found copybook and add its own `COPY` statements as edges from the copybook; a missing nested member is Unresolved.
- Alternate inclusion syntax (`++INCLUDE X`, `-INC X`) counts as COPY when present.
- An unseen copybook's layout, field sizes, and 88-levels are `Unknown (not analyzed)`; never infer them from the name or usage.

### Datasets without a program match

A DD with no matching `SELECT ... ASSIGN` in the programs read (for example `AUDITOUT`) is `Unknown - may be opened by a called or unread program`; Non-blocking unless it is in scope.

### Expanding hops

Expand to the next hop only when the question needs it (for example "how is X run": job -> step -> PROC -> program; dataset flow: writer step -> DSN -> reader step). State the hop depth reached. Do not read a dependency in full only to list it.

## Reverse lookups

Use `textSearch` with each pattern that applies (case-insensitive; allow several spaces after the verb):

- **Callers of program X:** `CALL 'X'`, `CALL "X"`, `PGM=X`, `RUN PROGRAM(X)`, `PROGRAM('X')` (CICS LINK/XCTL), and `'X'` as a VALUE or MOVE literal (a dynamic-call candidate: Inference until the CALL path is seen).
- **Includers of copybook X:** `COPY X`, `EXEC SQL INCLUDE X`, `++INCLUDE X`, `-INC X`. Record where it is included and any `REPLACING`. Nested includers (copybooks that `COPY X`) lead to their own includers.
- **JCL members including X:** `INCLUDE MEMBER=X`.
- **Executors of PROC P:** `EXEC P`, `EXEC PROC=P`.
- **Users of dataset D:** `DSN=D` (classify read or write by DISP, as in Forward edges).
- **Users of table T:** `FROM T`, `INTO T`, `UPDATE T`, `DELETE FROM T`, and the DCLGEN for T.
- **Users of queue Q:** the queue name literal, then the MQOPEN that uses it.

Rules:

- The same member in several folders (local, Zowe data-set folder, Markdown copy) is one artifact: cite the raw local copy and never count copies as separate callers or includers.
- Whether a dependent uses a changed field needs the dependent's source read; without it the classification is Inference with a score. Impact classes are in `.github/skills/impact-analysis/references/impact-classes.md`.

## Coverage statement

Every forward or reverse answer ends with one coverage line: folders searched, Zowe data-set folders listed (search coverage there Unknown), hop depth reached, and "Artifacts outside the workspace are not analyzed." No hits means Unknown, never "no callers" or "not used".

## Required next

- Turn every Unresolved and Dynamic-unknown edge into a `Required next:` item (Category: missing source artifact or dependency question). Blocking only if the edge lies on the path the question asks about; otherwise Non-blocking.
- When a change to an artifact is proposed and its dependents may lie outside the workspace, add: "Retrieve all programs that `COPY <name>` (or call `<name>`) for impact assessment." Blocking for a cross-program impact analysis, otherwise Non-blocking.
- Format: `shared/templates/required-next-format.md`.

## Output shape

```markdown
| From | Edge | To | Evidence (file, src:n) | Status | Label |
|---|---|---|---|---|---|
| ZZBILL01 | CALL-static | ZZRATE02 | programs/ZZBILL01.cbl, src:210 `CALL 'ZZRATE02'` | Unresolved | Confirmed (95) |
```

- The label rates the edge itself (the statement was read). A dynamic target resolved from one visible VALUE with no other MOVE on the path is Confirmed; otherwise Inference.
- In chat, show the edges that answer the question plus Unresolved, Dynamic-unknown, and System edges, counts per status, and the coverage line; show the full table only when asked.

## Hard constraints

- Never resolve a dynamic target, symbolic, or variable resource name without a visible value; write `Unknown - To be confirmed`.
- A folder name is not evidence of a data set name. `.github/` and `shared/` are never evidence.
- When a Blocking edge is Unresolved, continue in partial mode with the remaining evidence and lead `Required next:` with it.
