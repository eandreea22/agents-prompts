# trace-dependencies - reference: JCL, symbolics and utilities

Read for any JCL or PROC member in batch mode. Exercised by `samples/retro-app/`; a rule the sample does not exercise says so.

## DD rows

| DD | Row |
|---|---|
| `STEPLIB`, `JOBLIB` (concatenation: the unnamed DDs that follow) | `STEPLIB-JOBLIB`, one row per library, qualifier `order n`. IBM-supplied libraries (`SDSNLOAD`, `SCSQLOAD`) are `System` |
| `SYSIN` with `DSN=lib(member)` | `CTL-CARD` to the member; `Resolved` when the member is in the workspace |
| `DSN=` with `DISP=SHR` | `DSN-read` |
| `DISP=(NEW,...)` or `(MOD,...)` | `DSN-write` |
| `DISP=OLD` | `DSN-readwrite`, Inference: JCL alone does not give the OPEN mode; the program is not read here |
| `&&name` or a `PASS` disposition | `DSN-temp`, passed to the later step that names it; not exercised by the sample |
| `DSN=*.STEP.DD` or `*.STEP.PROCSTEP.DD` (backreference) | the row of the DD it names, with the same dataset; qualifier `DD-backref *.STEP.DD`. Look first for an override of that DD in the job, then the PROC |
| `SYSOUT`, `DUMMY`, `DD *` | no dataset row |

- A GDG name keeps its base and puts the generation in the qualifier: `(+1)` with `NEW` is a write, `(0)` and `(-1)` with `SHR` are reads. `(+1)` written and then read in one job is the same generation.
- Instream data is read for `RUN PROGRAM(x) PLAN(p)` under `IKJEFT01`: one `RUN-PROGRAM` row and one `USES-PLAN` row, at the line of the statement. Instream `DEFINE` and `DELETE` for `IDCAMS` give `IDCAMS-DEFINE` and `IDCAMS-DELETE`.
- `COND=(n,LT,step)` gives a `STEP-NEXT` row from that step to the one carrying the `COND`, qualifier `bypassed when step RC > n`. An `IF (step.RC = 0) THEN` gives a `STEP-NEXT` row from the step it names to the first step inside the `IF`, with the condition as written.
- `JCLLIB ORDER` gives one `JCLLIB-ORDER` row per library, in order. `INCLUDE MEMBER=x` gives `JCL-INCLUDE`.

## Programs and utilities

| Program | What is read |
|---|---|
| `SORT`, `ICEMAN` | `SORTIN` and `SORTOUT` through their DD rows; the `SYSIN` card member as `CTL-CARD` |
| `IDCAMS` | `DEFINE` and `DELETE` from instream or the card; `REPRO` through its `INFILE` and `OUTFILE` DD rows |
| `IEBGENER`, `IEBCOPY` | `SYSUT1` and `SYSUT2` through their DD rows |
| `IEFBR14` | its DDs only |
| `IKJEFT01`, `IKJEFT1A`, `IKJEFT1B` | `SYSTSIN` as above |
| `DSNUTILB` | `LOAD` and `UNLOAD` targets when the card is visible |
| FTP, NDM | `Unknown - To be confirmed` |

All of these are `System`: they are never requested as missing.

## PROC calls and symbolics

- `EXEC PROC=x` or `EXEC x` gives `EXEC-PROC`; a PROC that is not in the workspace is `Unresolved`. The EXEC overrides stay in the qualifier.
- On the PROC itself, keep the raw pattern as written (`&HLQ..LOADLIB`) and the default value in the qualifier. A pattern whose default is visible is `Resolved`.
- At a job step that calls the PROC, write job-instance rows (From `JOB/STEP/PSTEP/DD`) with the symbolics resolved in this order: the EXEC override, then a `SET` of the job, then the PROC default. A value that comes from a `SET` is Inference, because that order is the plan's and has not been verified on the system. A name with no visible value keeps its pattern and the status `Dynamic-unknown`.
- A `//PSTEP.DD` statement in the job replaces that PROC DD for the run: write a `PROC-DD-override` row, write the job's dataset, and leave the PROC's own dataset out of the instance rows. A backreference to an overridden DD resolves to the override.
- A single `&` collapses `..` to `.` after substitution (`&HLQ..LOADLIB` gives `SYN.STKT.LOADLIB`).

## Not exercised by the sample

`DSN-temp`, `IDCAMS-DELETE`, `AIX` and `PATH` definitions, `DSNUTILB`, `IEBCOPY`, a concatenated `SORTIN`, nested PROCs and an `INCLUDE` inside a PROC. Treat them with the same rules and mark the result Inference until a real member confirms them.
