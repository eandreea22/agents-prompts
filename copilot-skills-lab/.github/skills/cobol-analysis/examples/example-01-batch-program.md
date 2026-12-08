# Example: cobol-analysis on a batch COBOL program

Illustrative walkthrough with synthetic `ZZ` names. Reference material only; `.github/skills/cobol-analysis/SKILL.md` and its references are authoritative.

## Request

```
Explain ZZBILL01 and review it before the Q4 billing-fees change.
```

## Workspace

```
programs/
  ZZBILL01.cbl        <-- the subject
  ZZCUST01.cpy        <-- copybook (available)
  ZZDAT01.cpy         <-- copybook (available)
  ZZRATE02.cbl        <-- called program (available)
documents/
  BR-002-billing-fees-spec.md
```

No prior analysis files exist.

## Skill execution (abridged)

1. **Locate and read** `programs/ZZBILL01.cbl` in full. PROGRAM-ID and PROCEDURE DIVISION present: it is a program.
2. **Read** `.github/skills/cobol-analysis/references/cobol-rules.md`.
3. **Markers detected:** `EXEC SQL`, `COPY ZZCUST01`, `COPY ZZDAT01`, `CALL 'ZZRATE02'`. No `EXEC CICS`, no MQ calls, no VSAM `SELECT`.
   - Read `shared/checklists/db2.md` (SQL present).
   - Read `.github/skills/cobol-analysis/references/call-resolution.md` (static CALL present).
   - CICS, MQ, and VSAM checklists are not read.
4. **Forward edges** (one level, per the "Forward edges" section of `shared/references/dependency-search.md`):
   - Copybooks ZZCUST01, ZZDAT01: in workspace. No `copybooks/ZZCUST01.md` or `copybooks/ZZDAT01.md` exists, so no reuse question.
   - Called program ZZRATE02: in workspace, static CALL from `2100-CALC-AMOUNT`. Not analyzed in full here.
   - DB2 tables `CUSTOMER`, `BILLING_FEE`: named in `EXEC SQL`. No DDL or DCLGEN in workspace.
5. **Findings** recorded in the finding format with COBOL reference blocks.
6. **Required next** collected: DDL for both tables; the rounding rule in the spec.

No files are written.

## Chat answer (abridged)

```
1. Program: ZZBILL01 - batch COBOL program with embedded DB2. Source read in full.
2. Purpose: computes monthly billing fees per customer. Confirmed.
3. Control flow: 0000-MAIN performs 1000-INIT, 2000-PROCESS until end of cursor, 9000-TERM; ends with GOBACK. Confirmed.
4. Dependencies:
   | Artifact | Type | Where used | Status | Label |
   | ZZRATE02 | program (static CALL) | 2100-CALC-AMOUNT | Resolved | Confirmed |
   | ZZCUST01 | copybook | WORKING-STORAGE | Resolved | Confirmed |
   | ZZDAT01 | copybook | WORKING-STORAGE | Resolved | Confirmed |
   | CUSTOMER | DB2 table | 2000-PROCESS cursor | Unresolved (no DDL) | Confirmed |
   | BILLING_FEE | DB2 table | 2200-INSERT-FEE | Unresolved (no DDL) | Confirmed |
5. Findings: 1 (SQLCODE not tested after INSERT in 2200-INSERT-FEE).
6. Confidence: Confirmed (72/100) - source read in full; DB2 schema not verified.
7. Required next:

   Blocking
   1. DB2 DDL: CUSTOMER
      ...

   Non-blocking
   2. Document: expected rounding for late fee
      ...

Suggested next: impact-analysis - the billing-fees change needs callers and jobs that run ZZBILL01.
```

The `Required next:` items follow `shared/templates/required-next-format.md`; they are abridged here.

## What this illustrates

- Progressive loading: only the references matching the program's markers were read.
- One level only: ZZRATE02 is listed, not analyzed; callers of ZZBILL01 are not searched.
- Read-only: the answer stays in chat and ends with `Suggested next:` instead of running another skill.
