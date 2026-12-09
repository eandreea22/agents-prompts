# Example: test-planning on a copybook change

Illustrative walkthrough with synthetic names, not rules. Read-only: the skill answers in chat and writes no files.

## Request

```text
CR-2026-089 widens CUST-STATUS to PIC XX. Which unit tests do we need and what data?
```

## Workspace (synthetic)

```text
programs/ZZBILL01.cbl
programs/ZZREPT02.cbl
copybooks/ZZCUST01.cpy
jcl/ZZBILJOB.jcl
documents/CR-2026-089-cust-status-widening.md
```

An earlier `impact-analysis` run on CR-2026-089 is available in chat: ZZCUST01 and ZZBILL01 `direct`, ZZREPT02 `indirect` (recompile only), ZZBILJOB `potential`.

## Skill execution (abridged)

1. Subject and change: widen `ZZ-CUST-STATUS` in copybook ZZCUST01 from one to two bytes; ZZBILL01 moves it to `WS-STATUS-OUT PIC X` (src:118).
2. Components from the impact analysis; no reverse lookup re-run.
3. Scenarios per `.github/skills/test-planning/references/test-scenarios.md`: positive, negative, boundary (one-byte and two-byte status, first and last record), exceptional (the handled `SQLCODE` not-found path on CUSTOMER; empty input).
4. What to verify and how observed: the status field in the record written to DD `BILLOUT`, and the step return code of STEP02.BILL.
5. Data per `.github/skills/test-planning/references/test-data-rules.md`: conditions only; no customer record is invented.
6. File-based testing applies: ZZBILL01 writes through DD `BILLOUT` in STEP02.BILL (Confirmed, ZZBILJOB). The input DD for the customer records is not established from the members read.

## Chat answer (abridged)

```text
Subject: CR-2026-089 - widen ZZ-CUST-STATUS (ZZCUST01) from PIC X to PIC XX.

| Component | Type     | In scope because                                   | Label          |
|-----------|----------|----------------------------------------------------|----------------|
| ZZCUST01  | copybook | the changed layout                                 | Confirmed      |
| ZZBILL01  | program  | moves the field to WS-STATUS-OUT PIC X (src:118)   | Confirmed      |
| ZZREPT02  | program  | includes ZZCUST01, no field reference; recompile    | Inference (75) |
| ZZBILJOB  | job      | STEP02.BILL runs ZZBILL01                          | Confirmed      |

| ID    | Component | Scenario                        | Type     | Condition   | Verify                                   | How observed          | Label          |
|-------|-----------|---------------------------------|----------|-------------|------------------------------------------|-----------------------|----------------|
| TC-01 | ZZBILL01  | two-byte status accepted        | positive | normal      | both bytes reach the billing record      | status field, BILLOUT | Confirmed      |
| TC-02 | ZZBILL01  | one-byte status still accepted  | positive | boundary    | value unchanged, no padding error        | status field, BILLOUT | Confirmed      |
| TC-03 | ZZBILL01  | status value not in the 88-list | negative | exceptional | the handled reject path is taken         | step RC, STEP02.BILL  | Inference (70) |
| TC-04 | ZZBILL01  | single-record and empty input   | positive | boundary    | run completes; no record written on empty| BILLOUT, step RC      | Inference (65) |
| TC-05 | ZZBILL01  | customer row absent in CUSTOMER | negative | exceptional | the handled not-found path is taken      | step RC, error record | Confirmed      |
| TC-06 | ZZREPT02  | recompile with the new layout   | positive | normal      | output fields unchanged against a baseline| report output        | Inference (75) |

Dependencies to cover: ZZCUST01 layout (impact analysis), CUSTOMER table access in ZZBILL01 (source read),
STEP02.BILL return code tested by STEP03 COND (ZZBILJOB, Confirmed), ZZRATE02 call: Unknown (not analyzed).

Test data:
- TC-01: a customer record whose status field holds a two-byte value. Create: no two-byte data can exist before the change. Source file: Unknown - To be confirmed.
- TC-02: a record whose status field holds a single byte, left-aligned. Reuse if an existing sample file matches the current layout; stale-layout copies are unsuitable.
- TC-03: a status value outside the 88-level list in ZZCUST01 (list cited, values not invented). Create.
- TC-05: a customer key with no matching CUSTOMER row. Create; never taken from production data.

Files: input DD for the customer records is Unknown - To be confirmed (not established in the members read).
Output: DD BILLOUT in STEP02.BILL; validate the status field position and length against ZZCUST01 after the change.

Coverage: ZZBILL01 positive, negative, boundary and exceptional; ZZREPT02 recompile only; ZZBILJOB step
return code only. Out of scope: ZZRATE02 (source not in the workspace) and any end-to-end run.
Not validated in the current environment.

Required next:

Blocking
1. JCL: ZZBILJOB input DD for the customer records
   Reason: TC-01 to TC-05 need the file the step reads
   Needed to determine: which DD and layout the test input must satisfy
Non-blocking
2. COBOL: ZZRATE02
   Reason: called from ZZBILL01; its return codes may need their own scenarios
   Needed to determine: whether the status change reaches the rate call

Suggested next: documentation-generation - write the test plan and cases under tests/
```

## What this illustrates

- Dependencies are taken from the earlier `impact-analysis` run, not re-derived here.
- Every scenario names what to verify and where the tester sees it; none asserts a result.
- Data is expressed as conditions; no record, row or dataset name is invented, and an unresolved file is `Unknown - To be confirmed` with a `Required next:` item.
- `Actual result` and `Status` do not appear: they belong to the tester, in the files `documentation-generation` writes.
