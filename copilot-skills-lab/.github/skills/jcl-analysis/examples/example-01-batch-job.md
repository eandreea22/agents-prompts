# Example: jcl-analysis on a batch billing job

Illustrative walkthrough with synthetic names. Read-only: the skill answers in chat and writes no files.

## Request

```text
Explain the ZZBILJOB batch job.
```

## Workspace (synthetic)

```text
jcl/ZZBILJOB.jcl       the subject
proc/ZZBPROC.proc      cataloged PROC run by STEP02
programs/ZZBILL01.cbl  run inside ZZBPROC
```

## Skill execution (abridged)

1. Locate `jcl/ZZBILJOB.jcl` by name; content starts with `//ZZBILJOB JOB`.
2. Read the member and `.github/skills/jcl-analysis/references/jcl-rules.md`.
3. STEP02 is `EXEC ZZBPROC`: find `proc/ZZBPROC.proc` (available). Its step BILL runs `PGM=IKJEFT01` with SYSTSIN `RUN PROGRAM(ZZBILL01) PLAN(ZZBPLAN)`, so the program run is ZZBILL01 under plan ZZBPLAN.
4. STEP03 runs SORT; its SYSIN has `SORT FIELDS=(1,10,CH,A)` and `SUM FIELDS=NONE`.
5. No IDCAMS step, so `shared/checklists/vsam.md` is not read.
6. Read `.github/skills/jcl-analysis/references/dataset-tracking.md` for the DD table.
7. STEP03 has `COND=(4,LT,STEP02.BILL)`: read `.github/skills/jcl-analysis/references/condition-handling.md`. Bypass when 4 < RC(BILL), so STEP03 runs only if BILL ends with RC 0 to 4, and is bypassed after an abend.
8. STEP04 (IEFBR14 cleanup) has no COND and no EVEN: after an abend in BILL it is bypassed, so the temporary work file is not deleted.

## Chat answer (abridged)

```text
ZZBILJOB: daily billing extract and sort (Inference (70): from step and dataset names; no job documentation).
PROC resolved: ZZBPROC (Confirmed).

| Step         | Program run              | Control / PARM                   | Runs when                         | Label     |
|--------------|--------------------------|----------------------------------|-----------------------------------|-----------|
| STEP01       | IEFBR14                  | -                                | always                            | Confirmed |
| STEP02.BILL  | ZZBILL01 (via IKJEFT01)  | RUN PROGRAM(ZZBILL01) PLAN(ZZBPLAN) | STEP01 RC = 0 (IF/THEN)        | Confirmed |
| STEP03       | SORT                     | SORT FIELDS=(1,10,CH,A); SUM FIELDS=NONE | BILL RC <= 4; not after abend | Confirmed |
| STEP04       | IEFBR14                  | -                                | not after abend                   | Confirmed |

| Step        | DD      | DSN                         | DISP             | GDG  | R/W   |
|-------------|---------|-----------------------------|------------------|------|-------|
| STEP02.BILL | BILLOUT | HLQ.TEST.BILLING.DAILY      | (NEW,CATLG,DELETE) | (+1) | write |
| STEP03      | SORTIN  | HLQ.TEST.BILLING.DAILY      | SHR              | (+1) | read  |

Finding: STEP04 cleanup is bypassed after an abend in STEP02.BILL.
Evidence:
  JCL: ZZBILJOB
  Step: STEP04
  DD: WORK
  Evidence: "//STEP04 EXEC PGM=IEFBR14"
Impact: the temporary work file stays allocated; a rerun from STEP01 may fail on DISP=NEW.
Confidence: Confirmed (85) - JCL and PROC read in full.
Recommendation: add COND=EVEN to STEP04 or wrap it in IF (ABEND | STEP02.BILL.RC <= 4).
Not validated in the current environment.

Required next:
Non-blocking
1. Document: return-code conventions of ZZBILL01 - needed to confirm that RC 4 is a warning, not an error.

Suggested next: cobol-analysis - explain ZZBILL01, the program STEP02 runs.
```

## What this illustrates

- IKJEFT01 is reported by the program it runs (`RUN PROGRAM`), not as IKJEFT01.
- COND is read as "bypass when n op RC is true" and restated in plain words.
- Conditional reads: the VSAM checklist is skipped because no IDCAMS step exists.
- The answer ends with `Suggested next:`; writing `jobs/ZZBILJOB.md` is left to documentation-generation when the user asks.
