# JCL review rules

Repository-wide reference. Short summary of JCL review conventions, used across skills and skills' references.

For the production checklist, see `../../simple-agents/instructions/jcl.instructions.md`. For skill-local detail, see `../skills/jcl-analysis/references/`.

## Job structure

- **JOB card** — `//JOBNAME JOB (accounting), 'description', CLASS=X, MSGCLASS=Y`.
- **Step** — `//STEPNAME EXEC PGM=<program>` or `//STEPNAME EXEC PROC=<proc>`.
- A job runs steps sequentially unless the agent's `IF/THEN/ELSE/ENDIF` or step-level `COND=` says otherwise.
- Job-level parameters (`REGION=`, `TIME=`, `NOTIFY=`) apply to all steps unless overridden.

## PROCs

- A **PROC** is a reusable JCL fragment. `//STEPNAME EXEC PROC=MYPROC` or `//STEPNAME EXEC MYPROC` invokes it.
- **Symbolics** (`&VAR`) are substituted at run time. The invoker provides their values.
- **In-stream PROC**: `//PROCNAME PROC` inside the job itself, ending with `//PROCNAME PEND`.
- **Cataloged PROC**: in a system PROC library.

## DD statements

- `//DDNAME DD DSN=<dataset>,DISP=<status>,...` associates the program's logical file name with a physical dataset.
- **DISP** — `(status, normal-end, abnormal-end)`. Example: `DISP=(NEW,CATLG,DELETE)`.
- **GDG** — `DSN=HLQ.ABC.GDG(+1)` is the next generation; `(0)` is the current; `(-1)` is prior.
- **DD DUMMY** — satisfies the DD without actually reading or writing.
- **DD SYSOUT=X** — output goes to a spool class.
- **Instream data** — `//SYSIN DD *` followed by data lines, ending with `/*`.

## Condition handling

- **`COND=`** on a step — classic condition logic. `COND=(4,LT,PREVIOUSSTEP)` means "skip this step if prior step's RC was ≥ 4".
- **`IF/THEN/ELSE/ENDIF`** — preferred modern style. `IF STEP1.RC = 0 THEN ... ENDIF`.
- A step's return code (RC) is in `STEPNAME.RC`.
- Program abend returns an abend code, not an RC. Condition tests against RC do not catch abends.

## Dataset lifecycle

- A dataset referenced by multiple jobs is a cross-job dependency.
- **CATLG** places a dataset in the catalog so it can be referenced by name later.
- **DELETE** on normal end removes a temporary dataset.
- GDG generations compete: multiple jobs writing `(+1)` in sequence create multiple new generations.

## Restart and recovery

- **RESTART=STEPNAME** restarts the job from that step. Prior-step datasets must still exist and be consistent.
- **CHKPT** macros and `//SYSCKEOV DD` enable mid-job checkpoints (less common now).
- Steps that are not idempotent (e.g., writing to a GDG) require careful restart planning.

## Utilities

- **IEFBR14** — no-op program; used to allocate or delete datasets.
- **IDCAMS** — VSAM utility (DEFINE CLUSTER, DELETE, REPRO, etc.).
- **SORT** — DFSORT or SyncSort. SORTIN / SORTOUT / SORTWK.
- **IKJEFT01** — TSO/E utility; runs TSO commands in batch.
- **IEBGENER, IEBCOPY** — copy utilities.
- Treat these as system-supplied: do not request them as missing.

## Common defects to look for

- Missing `DISP=SHR` on a dataset read by concurrent jobs (locks).
- `DISP=NEW` without a space allocation.
- GDG reference `(+1)` written without the base being defined.
- RC-based `COND` logic that doesn't account for abends.
- Hard-coded dataset names where symbolics would be clearer.
- Prod and test dataset names collocated without clear separation.
- A step that depends on prior-step output but doesn't check the prior step's RC.

See also:
- `../skills/jcl-analysis/references/dataset-tracking.md`
- `../skills/jcl-analysis/references/condition-handling.md`
- `../shared/references/no-fabrication.md`
