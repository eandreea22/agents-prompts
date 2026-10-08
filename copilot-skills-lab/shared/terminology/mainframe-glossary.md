# Shared terminology — mainframe glossary

Short definitions of mainframe terms used across skills. Reference-only: skills do not need to read this unless an uncommon term appears in a user request.

For a longer, repo-wide glossary with cross-links to rules and standards, see `../../references/glossary.md`.

## Programming artifacts

- **COBOL program** — procedural program with `IDENTIFICATION DIVISION`, `ENVIRONMENT DIVISION`, `DATA DIVISION`, `PROCEDURE DIVISION`. Identified by `PROGRAM-ID`.
- **Copybook** — reusable record layout or paragraph fragment, included via `COPY <name>`.
- **FD (File Definition)** — in `FILE SECTION`; names the file and its record structure.
- **Working-storage** — data items persisting for the program's lifetime.
- **Linkage section** — parameters passed from a caller.
- **Static CALL** — `CALL 'LITNAME'`. Resolution is at link-edit time; target is a specific module.
- **Dynamic CALL** — `CALL variable`. Resolution is at run time; target may vary.

## Job control

- **JCL** — Job Control Language. Scripts that describe batch execution: steps, programs, datasets, conditions.
- **PROC** — a reusable JCL procedure, invoked by `EXEC PROC=`.
- **Step** — one `//stepname EXEC` in a JCL job.
- **DD statement** — Data Definition. Associates a program's logical file (DD name) with a physical dataset.
- **GDG** — Generation Data Group. A versioned dataset family addressed by generation (`(+1)`, `(0)`, `(-1)`).
- **Symbolic** — a JCL variable substituted at run time (e.g., `&DATE`).
- **Condition code** — step return value. Controls downstream step execution via `COND=` or `IF/THEN/ELSE/ENDIF`.
- **Abend** — abnormal end. System abends are `S0C7`, `S806`, etc.; user abends are `U<nnnn>`.

## Data stores

- **Sequential dataset** — read/written start-to-end.
- **PDS / PDSE** — Partitioned Data Set. Container of members (programs, copybooks, JCL, etc.).
- **VSAM KSDS** — Key-Sequenced Dataset. Records indexed by key.
- **VSAM ESDS** — Entry-Sequenced Dataset. Records in insertion order.
- **VSAM RRDS** — Relative-Record Dataset. Records by relative number.
- **Alternate index** — secondary index on a VSAM file.

## DB2

- **DBRM / plan / package** — compiled SQL artifacts bound into DB2 for execution.
- **DCLGEN** — Declaration Generator; produces a COBOL copybook from a DB2 table definition.
- **SQLCODE** — the status returned by every embedded SQL call. 0 = success, +100 = not found, negative = error.
- **Cursor** — named iteration over an SQL result set.
- **Unit of work** — the span between commits, bounded by `COMMIT` or `ROLLBACK`.

## CICS

- **Transaction** — a CICS invocation unit, identified by a 4-character ID.
- **LINK / XCTL** — synchronous program invocation. LINK returns; XCTL does not.
- **COMMAREA** — Communication Area. Byte buffer passed between CICS programs.
- **BMS map** — Basic Mapping Support; defines a terminal screen layout.
- **Syncpoint** — explicit commit point in CICS, typically `EXEC CICS SYNCPOINT`.

## MQ

- **Queue manager (QM)** — the MQ server instance.
- **Queue** — persistent or non-persistent message holder.
- **MQOPEN / MQPUT / MQGET / MQCLOSE** — the primary verbs.
- **Correlation ID** — bytes used to match a reply to its request.
- **Poison message** — message that cannot be processed and is backed out repeatedly; typically routed to a dead-letter queue after N retries.

## Zowe and workspace

- **Zowe Explorer** — VS Code extension that connects to z/OS. Can download members locally or add a data-set folder to the workspace.
- **`[QUALIFIER]DATASET.NAME`** — the display-name convention of a temporarily-added Zowe data-set folder in the workspace (e.g., `[SDEV]HLQ.SRC.COBOL`).
- **Workspace** — VS Code's multi-root view. The analysis folder plus the Copilot customization folder, used as separate workspace roots.
