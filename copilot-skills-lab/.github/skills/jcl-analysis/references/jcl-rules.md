# jcl-analysis reference: JCL review checklist

Read by `.github/skills/jcl-analysis/SKILL.md` for every job or PROC.

## Job structure

- **JOB card**: accounting, CLASS, MSGCLASS, NOTIFY. Cite from source.
- **Job-level parameters**: `REGION=`, `TIME=`, `RESTART=`, `TYPRUN=`, `COND=` on the JOB card. Note each if present.
- **JCLLIB ORDER=**: PROC and INCLUDE search libraries. Record the library names; do not assume their content.

## Steps

- **Step name**: unique within the job (or PROC).
- **EXEC PGM=**: program run directly.
- **EXEC PROC=name** or **EXEC name**: PROC invoked. Steps inside a PROC are reported as `<jobstep>.<procstep>`.
- **PARM=**: string passed to the program.
- **COND=** and **IF/THEN/ELSE/ENDIF**: see `.github/skills/jcl-analysis/references/condition-handling.md`.

## DD statements

- **ddname**: logical name the program opens (matches a COBOL `SELECT ... ASSIGN TO`).
- **DSN**: dataset name; `&&name` is a temporary dataset.
- **DISP**: see `.github/skills/jcl-analysis/references/dataset-tracking.md`.
- **DCB**, **SPACE**, **UNIT**: note if present.
- **DD DUMMY**: satisfies the DD without I/O.
- **DD SYSOUT=x**: spool output.
- **DD \*** or **DD DATA**: in-stream data (often control cards).
- Concatenation: a DD with no ddname directly after another DD continues it.

## PROCs, symbolics, INCLUDE

- **In-stream PROC**: `//name PROC` ... `//name PEND` inside the job.
- **Cataloged PROC**: separate member; find it in the workspace by name.
- **Symbolics**: `&VAR` defaults on the PROC statement; overrides on the EXEC statement win.
- **Overrides**: `//procstep.ddname DD ...` on the invoking job replaces or adds a DD in the PROC step.
- **INCLUDE MEMBER=name**: inserts JCL from another member. If not found, the inserted statements are `Unknown`.

## Programs run through utilities

### IKJEFT01 (TSO batch, DB2 programs)

`PGM=IKJEFT01` (also IKJEFT1A, IKJEFT1B) runs TSO commands from SYSTSIN. A DB2 batch program is run with:

```text
//SYSTSIN DD *
  DSN SYSTEM(ssid)
  RUN PROGRAM(X) PLAN(Y) LIB('load.library') PARMS('...')
  END
```

- `RUN PROGRAM(X)` means the step runs program X, not IKJEFT01. Report X as the program run.
- `PLAN(Y)` is the DB2 plan; `SYSTEM(ssid)` is the DB2 subsystem.
- If SYSTSIN points to a dataset or member that is not in the workspace, the program run is `Unknown`; add it to `Required next:`.

### SORT (DFSORT / ICEMAN)

Control cards in SYSIN (or DFSPARM). Read and summarize:

- `SORT FIELDS=(start,length,format,A|D,...)` or `MERGE FIELDS=`; `SORT FIELDS=COPY` copies without sorting.
- `INCLUDE COND=` / `OMIT COND=`: record selection.
- `INREC` / `OUTREC` / `OUTFIL`: reformatting; `OUTFIL FNAMES=dd` writes to extra DDs.
- `SUM FIELDS=NONE`: removes duplicate keys.
- Inputs: SORTIN (or SORTINnn for MERGE); output: SORTOUT or OUTFIL DDs.

### IDCAMS

Control cards in SYSIN. Read `shared/checklists/vsam.md`. Typical commands:

- `DEFINE CLUSTER` / `DEFINE GDG` / `DEFINE ALTERNATEINDEX`: creates a VSAM cluster, GDG base, or AIX.
- `DELETE name [PURGE]`: deletes a dataset or cluster; `SET MAXCC=0` after it hides a not-found error.
- `REPRO INFILE(dd) OUTFILE(dd)` or `INDATASET`/`OUTDATASET`: copies data (load or unload).
- `PRINT`, `LISTCAT`, `VERIFY`: diagnostic or recovery.

### Other system utilities

- **IEFBR14**: does nothing; the DD statements allocate or delete datasets through DISP.
- **IEBGENER**: copies SYSUT1 to SYSUT2.
- **IEBCOPY**: copies or compresses PDS members.

Treat all of these as system members: never request them as missing.

## Common defects

- Missing DISP on an existing dataset: the default is `NEW`, which may not be what was intended.
- `DISP=OLD` on a dataset read by concurrent jobs: exclusive lock.
- `DISP=NEW` without SPACE on DASD: allocation failure.
- GDG `(+1)` written without a GDG base: allocation failure.
- `SET MAXCC=0` after IDCAMS commands other than an expected-not-found DELETE: hides real errors.
- Hard-coded dates or prod and test dataset names in the same job.

## Cite as

```text
JCL: <job name>              (or PROC: <name>)
Step: <step name>
DD: <ddname>
Evidence: "<quoted statement>"
```

The full finding format is in `shared/templates/finding-format.md`.
