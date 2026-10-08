# Template: per-job documentation

Produced by `jcl-analysis` (via `documentation-generation`) at `jobs/<JOB>.md`. One file per job.

```markdown
# <JOB>

## Purpose
<One paragraph. What the job does end-to-end.>

## Role in the analyzed scope
<Why this job is relevant to the current analysis.>

## Job-level parameters
<REGION, TIME, NOTIFY, TYPRUN, etc. From the JOB card.>

## Steps
<One row per step.>

| # | Step | Program / PROC | PARM | Condition | Purpose |
|---|---|---|---|---|---|
| 1 | STEP01 | IEFBR14 | — | — | Allocate workfile |
| 2 | STEP02 | ZZBILL01 | 'MODE=DAILY' | IF STEP01.RC = 0 | Run daily billing |

## DD statements per step
<For each step, one table with DD name, DSN, DISP, GDG generation,
 and purpose.>

### STEP01
| DD | DSN | DISP | Purpose |
|---|---|---|---|
| WORKFILE | HLQ.PROD.BILLING.WORK | (NEW,CATLG,DELETE) | Daily workfile |

### STEP02
...

## Called programs and PROCs
<One row per unique program or PROC invoked. Mark external vs. internal.>

## Datasets
<One row per unique DSN referenced by the job. Classify prod/test/dev.>

## Condition handling
<Describe the control flow between steps. Note any abend-handling.>

## Restart implications
<Which steps are idempotent? Which require special restart procedure?>

## Observations and risks
<Significant findings in the five-field format.>

## Missing dependencies
<Called PROCs or programs not available; dataset definitions not available.>

## Evidence
<Reference blocks for the JCL source.>

## Confidence
<Label + score + justification.>

## Review areas
```

## Rules

- One job per file; one PROC per file (file name includes `.proc.md` suffix if the subject is a PROC).
- Register in the parent `analysis-index.md` under Files written.
- A job that invokes multiple PROCs produces one job file plus zero or more PROC files (only created if the PROC is read in full and the current task calls for its documentation).

See also:
- `../SKILL.md`
- `../references/jcl-rules.md`
- `../references/dataset-tracking.md`
- `../references/condition-handling.md`
- `../../../shared/templates/finding-format.md`
