# Example: jcl-analysis on a batch billing job

Illustrative walkthrough. Synthetic names.

## Request

```
/analyze-program ZZBILJOB — document the Q4 billing-fees batch job
```

## Workspace

```
jcl/
  ZZBILJOB.jcl        <-- the subject
proc/
  ZZBPROC.proc        <-- cataloged PROC invoked by STEP02
programs/
  ZZBILL01.cbl        <-- invoked by ZZBPROC's internal step
```

## Skill execution (abridged)

1. **jcl-analysis/SKILL.md loads.**
2. **Read `jcl/ZZBILJOB.jcl`.**
3. **Enumerate steps:**
   - STEP01: `IEFBR14`, allocates workfile.
   - STEP02: `EXEC ZZBPROC`, PROC invocation.
   - STEP03: `SORT`, sorts the daily extract.
   - STEP04: `IEFBR14`, deletes temporaries.
4. **DD enumeration.** Record all DD statements per step.
5. **STEP02 is a PROC call.** Load `proc/ZZBPROC.proc` (available). Enumerate PROC's internal steps:
   - PROC-STEP1: `EXEC PGM=ZZBILL01`, the billing program.
6. **Load `references/dataset-tracking.md`.** Check DISP.
   - Finding: `HLQ.PROD.BILLING.DAILY(+1)` is written in PROC-STEP1 and read in STEP03 as `(+1)` — same generation. OK.
7. **Load `references/condition-handling.md`.** Check condition flow.
   - STEP02 has `IF STEP01.RC = 0 THEN … ENDIF`. OK.
   - STEP03's `COND=(4,LT,STEP02)` means skip if STEP02 RC > 4. BUT STEP02 is a PROC invocation — the RC is the PROC's last step's RC (ZZBILL01). STEP03 does not check for abend in STEP02. **Finding:** abend-blind.
8. **Record missing items:**
   - Non-blocking: documentation of expected RC conventions in ZZBILL01.
9. **Escalate to `documentation-generation`** to write `jobs/ZZBILJOB.md` and `jobs/ZZBPROC.proc.md`.

## Output chat lines (abridged)

```
Output root: analysis/q4-billing-fees-batch/

1. **Documented:** ZZBILJOB (batch job) + ZZBPROC (invoked PROC).
2. **Files written:** analysis-index.md, jobs/ZZBILJOB.md, jobs/ZZBPROC.proc.md.
3. **Impact:** 1 direct (ZZBILJOB), 1 indirect (ZZBPROC), 1 potential (ZZBILL01 — program-level change in a different scope).
4. **Conflicts:** None found.
5. **Confidence:** Confirmed (76/100).
6. **Required next:**

   Non-blocking
   1. Document: RC conventions in ZZBILL01
      Category: missing documentation
      Reason: STEP03's COND is RC-based; need to know what ZZBILL01 returns
      Needed to determine: whether abend-blind COND is a bug or acceptable
      Retrieve: ask the development owner
      Owner: Unknown
```

## Finding example

In `jobs/ZZBILJOB.md`:

```markdown
Finding: STEP03's COND=(4,LT,STEP02) tests the PROC's final RC but does not catch an abend in the PROC's ZZBILL01 step.
Evidence:
  JCL: ZZBILJOB
  Step: STEP03
  DD: —
  Evidence: "COND=(4,LT,STEP02)"
Impact: direct — a ZZBILL01 abend would cause STEP03 to run against a partial or missing daily extract.
Confidence: Confirmed (85) — JCL read in full.
Recommendation: migrate to IF (STEP02.RC = 0 & NOT ABEND) THEN STEP03 ENDIF.
Not validated in the current environment.
```

## What this illustrates

- Multi-file analysis: job + PROC loaded; invoked program is a reference, not re-analyzed.
- Checklist-driven findings: condition-handling reference triggered the abend-blind finding.
- Chat answer: counts and action items; details in files.
