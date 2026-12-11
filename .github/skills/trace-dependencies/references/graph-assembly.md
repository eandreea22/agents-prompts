# trace-dependencies - reference: graph assembly

Read when inverting stored edges or deriving links. Input is the stored forward rows only; nothing is searched per member.

## Reverse index

- Invert each forward row: key by `To`, keep `Edge`, `From`, `Qualifier` and the edge ID. Every reverse row inverts exactly one forward row; a reverse row with no forward row is a defect.
- Split a shard by first letter above about 300 rows.
- Shard by the edge: `programs` (EXEC-PGM, RUN-PROGRAM, CALL-static, CALL-dynamic, CICS-LINK, CICS-XCTL), `copybooks` (COPY, COPY-REPLACING, SQL-INCLUDE), `procs-includes` (EXEC-PROC, JCL-INCLUDE, PROC-DD-override), `datasets` (DSN-read, DSN-write, DSN-readwrite, DSN-temp, STEPLIB-JOBLIB, JCLLIB-ORDER, IDCAMS-DEFINE, IDCAMS-DELETE, SELECT-ASSIGN, SORT-USING-GIVING), `tables` (TABLE-read, TABLE-write, DCLGEN-DECLARES, DDL-*, USES-PLAN), `queues-cics` (QUEUE-*, CICS-FILE, CICS-TSQ, CICS-TDQ, CICS-MAP, CICS-RETURN-TRANSID), `ctlcards` (CTL-CARD). `STEP-NEXT` is control flow inside one job and has no reverse row.
- A target with no row has no referencer in the workspace; outside the workspace it is Unknown. Never write "unused".
- A dynamic call with several candidates is listed under each candidate, Inference.
- Resolve a `SELECT ... ASSIGN` to a job DD here, not in extraction: match the program's DD name to the DD of the step that runs it, through `EXEC PGM=` or `RUN PROGRAM`.

## Derived job-to-job links

`JOB-FEEDS-JOB`: job A writes a dataset (a `DSN-write` or `DSN-readwrite`, including rows from an expanded PROC) and a different job B reads it. Use the dataset or GDG base as the key, not the generation. A key that is only defined, never read, gives no link. Always Inference: the scheduler order is Unknown without scheduler definitions. A dataset opened for update by one job and read by another is a link; a KSDS held `OLD` by one job only is not.

## Pages

- `flows/<JOB>.md`: a step table, then a Mermaid diagram of at most about 30 nodes and 50 edges; split by step range above that. Every node must exist in the edge files.
- `datasets.md`: dataset or GDG base, producers (job, step, DD, generation, DISP), consumers, definer.
- `callgraph/<subsystem>.md`: static calls only; a dynamic target appears only when resolved.
- `documents-map.md` and `DOC-MENTIONS`: a member named in a consolidated entry gets a derived, Inference-only row. It never counts toward Resolved and never toward inventory completeness.

## Gates (a run is not complete until all hold)

- Inventory count equals Extracted equals Carded.
- Every Unresolved and Dynamic-unknown target has exactly one `Q-nn`.
- Every job has a flow page; every Mermaid node exists in the edge files.
- Every reverse row inverts a forward row.
- A member named in a document and missing from the inventory is a `Required next:` item.
- Sampling: re-check max(10, 5%) of the edges against source, at least 2 per edge type; more than 2% wrong means re-extract the affected batches and double the sample.
