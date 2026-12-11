# trace-dependencies - reference: batch extraction

Read for batch mode. The edge types and statuses are in `shared/references/edge-types.md`; JCL detail is in `.github/skills/trace-dependencies/references/jcl-symbolics-utilities.md`.

## One block per member

```text
Member: STKUPD01   Type: COBOL   File: cobol/STKUPD01.cbl   Lines: 48
Brief: <one to three lines, from the source; no business intent beyond comments, which are Inference>

| ID | From | Edge | To | Qualifier | Line | Status | Label |
|---|---|---|---|---|---|---|---|
| E-B007-012 | STKUPD01 | CALL-static | STKVAL01 | - | 34 | Resolved | Confirmed |
```

- The columns are those of `shared/templates/retro-code-rows.md`; the block above leaves out the File column because the header line names the file, and the writer adds it when it renders `edges/B<nnn>.md`.
- Edge ID `E-B<batch>-<nnn>`: three digits, continuing across the members of a batch, never reused. A batch redone keeps its batch number and overwrites its file, so IDs restart inside it; a batch file with no entry in the batch log is redone, never appended to.
- From: the member for COBOL, copybook and DDL; `JOB/STEP[/DD]` for JCL; `PROC/PSTEP[/DD]` for a PROC; the object name for DDL.
- Line is the line in the member's own file. The qualifier is free text; keep step, DD, DISP, generation, section, `REPLACING` pattern or the variable that set a dynamic target.
- Label: `Confirmed` (no score) when the statement was read; `Inference (n)` with a 0-100 score for anything derived, such as `DISP=OLD` or a dynamic call with two candidates.
- A repeated edge with the same (From, Edge, To, Qualifier) collapses to its first line plus `+n`.

## Inventory pass (B1)

Read only the first about 40 lines of each member, type it by content, and return Member, Type, Library, Canonical file and Other copies; no edges and no brief. A subagent takes about 50 members. Duplicates follow the rule below.

## Typing by content

JOB (`//name JOB`), PROC (`PROC` and `PEND`), JCL include (DD statements only), COBOL (`PROGRAM-ID`), copybook (01-levels with `PIC`, no `PROCEDURE DIVISION`), DCLGEN (`DECLARE ... TABLE`), DDL (`CREATE TABLE`/`INDEX`/`VIEW`), BMS (`DFHMSD`), control card (utility statements such as `SORT FIELDS` or `REPRO`). Anything else is `Unknown - To be confirmed`: report it and ask.

## Size limits

- Close a batch at the first of three limits: about 6,000 source lines, about 40 members, or about 300 returned rows. Lines and members are known before the batch is read; rows are not (small JCL members average 4 to 5 rows each, so 300 rows is about 65 of them). A subagent that reaches 300 rows stops after the member it is on and returns the members it did not read, which become the next batch. Without subagents, halve all three.
- Batch numbers are assigned in the order the batches are planned and never change; the members returned unread go to a new batch number, not into a finished one.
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
