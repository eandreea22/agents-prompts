# jcl-analysis — skill reference: JCL review checklist

Checklist the skill applies when analyzing a JCL job or PROC. Loaded by default.

For the repo-wide summary, see `../../../references/jcl-rules.md`.

## Job structure

- **JOB card** — accounting, class, msgclass, notify. Cite from source.
- **Job-level parameters** — `REGION=`, `TIME=`, `RESTART=`, `TYPRUN=`. Note each if present.

## Steps

- **Step name** — must be unique within the job.
- **EXEC PGM= / EXEC PROC=** — program or procedure invoked.
- **PARM=** — character string passed to the program's run-time options.
- **COND=** — step-execution condition (see `condition-handling.md`).
- **IF/THEN/ELSE/ENDIF** — modern control block, preferred.

## DD statements

- **DD name** — the logical name the program uses.
- **DSN** — dataset name. Note the HLQ pattern (prod vs test).
- **DISP** — see `dataset-tracking.md`.
- **DCB** — logical record / block parameters. Note if present; usually inherited from the dataset's catalog entry.
- **SPACE** — allocation. Primary + secondary tracks or cylinders.
- **DD DUMMY** — satisfies the DD without I/O.
- **DD SYSOUT=X** — spool output.
- **DD *** or `DD DATA` — in-stream data.

## PROCs

- **In-stream** — defined within the job (`//name PROC` … `//name PEND`), used immediately.
- **Cataloged** — defined in a PROC library; invoked by name.
- **Symbolics** — `&VAR` substitution. Overrides supplied on the EXEC statement.

## Utilities

- **IEFBR14** — no-op; allocate/delete datasets.
- **IDCAMS** — VSAM utility.
- **SORT** — DFSORT/SyncSort; SORTIN/SORTOUT/SYSIN.
- **IKJEFT01** — TSO batch.
- **IEBGENER, IEBCOPY, IEHMOVE** — generic utilities.

Treat these as system-supplied: do not request as missing.

## Common defects

- **Missing DISP** — defaults to NEW; may not be what was intended.
- **DISP=OLD** on a dataset read by concurrent jobs — locks.
- **DISP=NEW** without SPACE — allocation failure.
- **GDG `(+1)`** written without base defined — allocation failure.
- **COND=(0,NE,PREVIOUSSTEP)** when PREVIOUSSTEP can abend — RC-based condition does not catch abends; see `condition-handling.md`.
- **Hard-coded dates** — annual-boundary bugs.
- **Prod and test dataset names in the same job** — risk of operating on prod unintentionally.

## Cite as

Use the JCL reference block:

```text
JCL: <job name>              (or PROC: <name>)
Step: <step name>
DD: <ddname>
Evidence: "<quoted statement>"
```

See also:
- `dataset-tracking.md`
- `condition-handling.md`
- `../../../shared/references/evidence-rules.md`
