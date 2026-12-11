# Retro code rows and files

The shapes of the code files of a retro set (Part B). `trace-dependencies` returns rows in these shapes and `documentation-generation` renders them unchanged. Both read this file, so a shape lives here once. The shapes of the document files are in `shared/templates/consolidation-rows.md`.

Field names, headers, labels, status terms and IDs stay English. Narrative prose follows the task language. Size limits: about 300 rows or 40 KB per file; Mermaid at most about 30 nodes and 50 edges per diagram.

Label column: `Confirmed` with no score, or `Inference (n)` with a 0-100 score. A derived row (a job-to-job link, DISP=OLD, a dynamic candidate, a mention in a document) is always `Inference (n)`.

## IDs

Never renumbered, reused or deleted. A new one takes the next free number.

| Prefix | Meaning |
|---|---|
| `E-B<batch>-<nnn>` | One edge, for example `E-B007-012`. A batch redone restarts inside its own batch number |
| `CON-nn` | One conflict (a differing copy, a document against code, a document against a document), shared with the document phases |
| `Q-nn` | One open question, one per aggregated Unresolved or Dynamic-unknown target |

## `inventory.md`

Split into `inventory-<TYPE>.md` above about 250 rows.

| Member | Type | Library | Canonical file | Other copies | Brief | Label | Batch | Status |
|---|---|---|---|---|---|---|---|---|

- Type: `JOB`, `PROC`, `JCL include`, `Control card`, `COBOL`, `Copybook`, `DCLGEN`, `DDL`, `BMS`, or `Unknown - To be confirmed`.
- One row per member name. The canonical file is local raw first, then `zowe-ds`, then a Markdown copy; every other copy is listed under Other copies.
- Status: `Pending`, `Extracted`, `Carded`, `Failed`. A document never creates a row.

## `edges/B<nnn>.md`

| ID | File | From | Edge | To | Qualifier | Line | Status | Label |
|---|---|---|---|---|---|---|---|---|

- Edge, To and Status follow `shared/references/edge-types.md` and `.github/skills/trace-dependencies/references/batch-extraction.md`. Line is the line in File.
- A job-instance row (a PROC expanded in a job) has From `JOB/STEP/PSTEP[/DD]`, and its File and Line point at the PROC statement.
- Dedupe key (From, Edge, To, Qualifier): a repeat collapses to its first line plus `+n`.

## `reverse/<shard>.md`

Shards: `programs`, `copybooks`, `procs-includes`, `datasets`, `tables`, `queues-cics`, `ctlcards`.

| To | Edge | From | Qualifier | Edge ID |
|---|---|---|---|---|

Each row inverts exactly one row of `edges/`. After the table, an optional second table `| To | Referencers |` gives the count per target; a target with none reads `no referencer in workspace; outside Unknown`. The first table is the only one with the header `To | Edge | From | Qualifier | Edge ID`.

## `members/<TYPE>/<MEMBER>.md`

`<TYPE>` is the inventory Type with spaces replaced by hyphens (`JCL-include`, `Control-card`). `Unknown - To be confirmed` is filed under `Unknown`.

A card built from stored rows only; no source is re-read. Always labelled `Depth: inventory card`; depth stays with `/generate-documentation`.

```text
# <MEMBER>
Type: <type>   Library: <library>   File: <canonical file>   Depth: inventory card   Batch: B<nnn>
## Brief
<one to three lines; comments are Inference>
## Uses
<table of its forward rows: Edge, To, Status, Edge ID>
## Used by
<table of referencers from reverse/: From, Edge, Edge ID; the count; or the no-referencer line>
## Unresolved
<its Unresolved and Dynamic-unknown rows, with the Q-nn>
## Document says
<only when Document use is guide: one line per consolidated entry that names this member: CE-nnn, the quote, Inference, the document and lines>
## Sources
<files read, other copies>
```

## `flows/<JOB>.md`, `flows/_network-<subsystem>.md` (the name follows the grouping the user approved)

- A job flow: a step table (Step, Executes, Kind, Condition, Reads, Writes) and a Mermaid diagram. Every node exists in `edges/`. Split by step range above the diagram limit.
- A network page: the job-to-job links (From job, To job, Through, Label `Inference`) and a Mermaid diagram. A link is derived and its order is Unknown without scheduler definitions.

## `datasets.md`, `callgraph/<subsystem>.md`

- `datasets.md`: Dataset or GDG base, Producers (job, step, DD, generation, DISP), Consumers, Definer, Label.
- `callgraph/<subsystem>.md`: static calls only; a dynamic target only when it is resolved.

## `conflicts.md` (code rows)

| ID | Kind | Side A | Side B | Severity | Required next |
|---|---|---|---|---|---|

Kind: `differing copy`, `document against code`, `document against document`. Each side is cited with its file and lines; neither is chosen. For a document against code row, the code describes current behaviour and the document claim stays Inference.

## Open questions

`required-next.md` follows `shared/templates/required-next-format.md`, project-set `Q-nn` body, including `Status`, `Answer` and `Date`. One item per unresolved or dynamic target, whatever the layout of the header line.

## `coverage.md`

| Library | Path or Zowe folder | Kind | Members | Search coverage | Extracted | Carded |
|---|---|---|---|---|---|---|

Search coverage for a `zowe-ds` folder is `Unknown`; a member with no referencer is never called unused.

## `progress.md` in Part B

`Phase:` `B1` to `B7`, then `done`. A batches table (Batch, Members, File, Status `Planned`, `Written`, `Logged`), a batch log (date, phase, batch, files written) and `Next action:` in one line. A batch file with no log entry is redone and overwritten.
