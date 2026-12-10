# Shared reference - dependency search

How to *find* dependencies and how to state what was covered. The edge model itself - the edge
types, their statuses and the row shape - is in `shared/references/edge-types.md`; this file
assumes it. Forward edges of one artifact are read by `cobol-analysis`, `copybook-analysis` and
`jcl-analysis`; the reverse lookups below are owned by `impact-analysis`. Read-only guidance: it
never writes files.

## Reverse lookups

Use `textSearch` with each pattern that applies (case-insensitive; allow several spaces after the verb):

- **Callers of program X:** `CALL 'X'`, `CALL "X"`, `PGM=X`, `RUN PROGRAM(X)`, `PROGRAM('X')` (CICS LINK/XCTL), and `'X'` as a VALUE or MOVE literal (a dynamic-call candidate: Inference until the CALL path is seen).
- **Includers of copybook X:** `COPY X`, `EXEC SQL INCLUDE X`, `++INCLUDE X`, `-INC X`. Record where it is included and any `REPLACING`. Nested includers (copybooks that `COPY X`) lead to their own includers.
- **JCL members including X:** `INCLUDE MEMBER=X`.
- **Executors of PROC P:** `EXEC P`, `EXEC PROC=P`.
- **Users of dataset D:** `DSN=D` (classify read or write by DISP, per the DSN rows in `shared/references/edge-types.md`).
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

## Hard constraints

- A folder name is not evidence of a data set name. `.github/` and `shared/` are never evidence.
- When a Blocking edge is Unresolved, continue in partial mode with the remaining evidence and lead `Required next:` with it.
