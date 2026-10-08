---
name: jcl-analysis
description: Read a JCL job (or PROC), map its steps, programs, DD statements, datasets, and condition handling. Entry skill for /analyze-program when the subject is a JCL job.
triggers: //<name> JOB, EXEC PGM=, EXEC PROC=, //<name> PROC, DD statements, a .jcl/.proc file
---

# Skill: jcl-analysis

## Purpose

Analyze a single JCL job or PROC: identify each step, the program it executes, the DD statements and datasets involved, the condition handling that gates step execution, and the dataset lifecycle. Does not analyze the programs invoked by the steps (that is `cobol-analysis`). Does not expand into cross-job dataset dependencies unless the current task requires it.

## Trigger conditions

Activate when any of these is true:
- The prompt names this skill as entry (`/analyze-program` with a JCL subject).
- The orchestrator detects `//<name> JOB`, `EXEC PGM=`, or `EXEC PROC=` markers.
- `cobol-analysis` finds a job that invokes a subject program and the current task benefits from JCL context.

## Execution steps

1. **Locate the source.** Find the raw JCL file by name. Not found → write no file, return `Required next:`.
2. **Read the full source.** For `EXEC PROC=`, note the PROC name and whether the PROC is in-stream or cataloged.
3. **Enumerate steps.** For each `//stepname EXEC …`:
   - Record step name.
   - Program invoked (`PGM=…`) or PROC invoked (`PROC=…` or implicit `EXEC name`).
   - `COND=` or `IF/THEN/ELSE/ENDIF` wrapping the step.
   - `PARM=` passed to the program.
4. **Enumerate DD statements per step.** For each DD:
   - DD name.
   - DSN (dataset name) or `DUMMY` or `SYSOUT=`.
   - `DISP=(status, normal-end, abnormal-end)`.
   - GDG generation (`(+1)`, `(0)`, `(-1)`) if present.
   - Load `references/dataset-tracking.md` for lifecycle rules.
5. **Analyze condition handling.** For non-trivial `COND=` or `IF/THEN/ELSE/ENDIF`, load `references/condition-handling.md`.
6. **Record findings:**
   - Missing `DISP` safety (`DISP=SHR` for concurrent reads, `DISP=OLD` for exclusive write).
   - GDG `(+1)` written without catalog setup.
   - Steps whose RC is not checked but is relied upon downstream.
   - Hard-coded dataset or date references that should be symbolics.
   - Restart implications.
7. **Collect missing items.** Called PROCs not available, invoked programs not available, dataset definitions not available.
8. **Escalate to `documentation-generation`** to write `jobs/<JOB>.md` using `templates/job-doc.template.md`.

## Human checkpoints

- If a PROC is invoked and not available in the workspace, ask whether to continue in partial mode (annotating the PROC as `Unknown (not analyzed)`) or to pause and request retrieval.

## References

- `references/jcl-rules.md` — the per-skill checklist.
- `references/dataset-tracking.md` — DISP, GDG, and dataset lifecycle rules.
- `references/condition-handling.md` — `COND=` vs. `IF/THEN/ELSE/ENDIF`; RC vs. abend behavior.
- `../../shared/references/evidence-rules.md`
- `../../shared/references/no-fabrication.md`
- `../../shared/templates/finding-format.md`
- `../../shared/templates/required-next-format.md`

## Templates

- `templates/job-doc.template.md`

## Examples

- `examples/example-01-batch-job.md`

## Hard constraints

- Never invent step names, DD names, or dataset names.
- IBM-supplied utilities (IEFBR14, IDCAMS, SORT, IKJEFT01, IEBGENER) — document from standard references; do not request them as missing.
- Never claim a dataset exists in production without explicit evidence.
- Treat the workspace as a partial view: downstream jobs reading this job's output may be unknown.
