# trace-dependencies - reference: batch extraction

Read for batch mode. The edge types and statuses are in `shared/references/edge-types.md`; JCL detail is in `.github/skills/trace-dependencies/references/jcl-symbolics-utilities.md`.

## One block per member

```text
Member: STKUPD01   Type: COBOL   File: cobol/STKUPD01.cbl   Lines: 52
Brief: <one to three lines, from the source; no business intent beyond comments, which are Inference>

| ID | From | Edge | To | Qualifier | Line | Status | Label |
|---|---|---|---|---|---|---|---|
| E-B007-012 | STKUPD01 | CALL-static | STKVAL01 | - | 34 | Resolved | Confirmed (95) |
```

- Edge ID `E-B<batch>-<nnn>`: three digits, continuing across the members of a batch, never reused. A batch redone keeps its batch number and overwrites its file, so IDs restart inside it; a batch file with no entry in the batch log is redone, never appended to.
- From: the member for COBOL, copybook and DDL; `JOB/STEP[/DD]` for JCL; `PROC/PSTEP[/DD]` for a PROC; the object name for DDL.
- Line is the line in the member's own file. The qualifier is free text; keep step, DD, DISP, generation, section, `REPLACING` pattern or the variable that set a dynamic target.
- Label: `Confirmed` when the statement was read; `Inference` with a score for anything derived, such as `DISP=OLD` or a dynamic call with two candidates.
- A repeated edge with the same (From, Edge, To, Qualifier) collapses to its first line plus `+n`.

## Typing by content

JOB (`//name JOB`), PROC (`PROC` and `PEND`), JCL include (DD statements only), COBOL (`PROGRAM-ID`), copybook (01-levels with `PIC`, no `PROCEDURE DIVISION`), DCLGEN (`DECLARE ... TABLE`), DDL (`CREATE TABLE`/`INDEX`/`VIEW`), BMS (`DFHMSD`), control card (utility statements such as `SORT FIELDS` or `REPRO`). Anything else is `Unknown - To be confirmed`: report it and ask.

## Size limits

- A batch holds at most about 6,000 source lines (roughly 8 to 10 COBOL programs, 15 to 20 JCL members or 25 to 30 copybooks) and returns at most about 300 rows. Without subagents, halve it.
- A member over about 1,500 lines is read in parts by division or section. Its edges keep the member's own line numbers, and the block says it was split. A member bigger than a batch is a batch of its own.

## Duplicates

The same member name in two libraries is one inventory row. The canonical file is local raw first, then `zowe-ds`, then a Markdown copy. Edges come from the canonical file only. When the copies differ, name the differing edges in a conflict item for `conflicts.md`; never merge them.

## Edges that only batch extraction needs

| Edge | Evidence | To |
|---|---|---|
| IDCAMS-DEFINE | `DEFINE GDG`, `CLUSTER`, `AIX` or `PATH` in `SYSIN` | the dataset named; qualifier gives the kind and its key attributes |
| IDCAMS-DELETE | `DELETE name` in `SYSIN` | the dataset deleted |
| DDL-INDEX-OF | `CREATE [UNIQUE] INDEX x ON t` | table t |
| DDL-FK-REFERENCES | `FOREIGN KEY ... REFERENCES t` | table t |
| DDL-VIEW-OF | `CREATE VIEW v AS SELECT ... FROM t` | table t |
| JOB-FEEDS-JOB | derived, see `graph-assembly.md` | job; always Inference |
| DOC-MENTIONS | derived from consolidated entries | member; always Inference |

VSAM `AIX-RELATE` and CSD `TRAN->PGM` / `FILE->DSN` edges are extracted only when the definitions are provided, otherwise Unknown. A utility's control-card action is read from its card member only when the question needs it; an `IDCAMS REPRO` is recorded through its `INFILE` and `OUTFILE` DD rows.

## What a batch never does

- Join across members: matching a program's `SELECT ... ASSIGN` to a job's DD is graph assembly, not extraction.
- Propose or apply company JCL rules.
- Create an inventory row from a document, or an edge from a mention.
