# Example: cobol-analysis on a batch COBOL program

Illustrative walkthrough. The content is synthetic (`ZZ…` names). This file is reference material, not an authoritative rule — the skill's `SKILL.md` and references are authoritative.

## Request

```
/analyze-program ZZBILL01 — document its purpose and dependencies for the Q4 billing-fees change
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

1. **Prompt loads** → activate `cobol-analysis` as entry.
2. **Orchestrator loads** `orchestrator.agent.md`.
3. **cobol-analysis/SKILL.md loads.**
4. **Read `programs/ZZBILL01.cbl`** in full (~1200 lines).
5. **Markers detected:** `PROGRAM-ID`, `EXEC SQL`, `COPY ZZCUST01`, `COPY ZZDAT01`, `CALL 'ZZRATE02'`.
   - Load `references/cobol-rules.md`.
   - Load `references/call-resolution.md` (static CALL present).
   - Load `references/embedded-exec.md` (SQL present).
6. **Map one level of dependencies:**
   - Copybooks: ZZCUST01, ZZDAT01 — both in workspace, no prior analysis — ask user whether to escalate to `copybook-analysis` or defer. User says "defer".
   - Called programs: ZZRATE02 — in workspace, no prior analysis — ask user. User says "escalate".
   - DB2 tables: `CUSTOMER`, `BILLING_FEE`. No DDL in workspace.
   - No CICS, no MQ.
7. **Escalate to `cobol-analysis`** recursively for ZZRATE02 (user approved).
   - ZZRATE02 analyzed; produces `programs/ZZRATE02.md`.
   - Returns to the ZZBILL01 flow.
8. **Impact classification:**
   - `ZZBILL01` — direct (subject of the change).
   - `ZZRATE02` — direct (called from `2100-CALC-AMOUNT`; business logic for rate).
   - `ZZCUST01` — direct (customer record layout used in `WORKING-STORAGE`).
   - `ZZDAT01` — indirect (date utilities; unlikely to change but affected by field widening).
   - `CUSTOMER` table — direct (billing-fee change touches `STATUS` column).
   - `BILLING_FEE` table — indirect (receives the fee row; schema stable).
9. **Record evidence** and build the per-program findings.
10. **Collect `Required next:`:**
    - Blocking: DDL for `CUSTOMER` and `BILLING_FEE`.
    - Non-blocking: Documentation of expected rounding (spec section 3.2 ambiguous).
11. **Escalate to `documentation-generation`** to write the output.

## Output files

```
analysis/q4-billing-fees/
├── analysis-index.md
└── programs/
    ├── ZZBILL01.md
    └── ZZRATE02.md
```

### Chat answer (abridged)

```
Output root: analysis/q4-billing-fees/

1. **Documented:** ZZBILL01 (COBOL batch program), with escalation to ZZRATE02.
2. **Files written:** analysis-index.md, programs/ZZBILL01.md, programs/ZZRATE02.md.
3. **Dependencies:** 4 found locally (ZZRATE02, ZZCUST01, ZZDAT01, DCLGEN for CUSTOMER — Unknown), 2 not available (DDL for CUSTOMER, DDL for BILLING_FEE).
4. **Confidence:** Confirmed (72/100) — source read in full; downstream DB2 schema not verified.
5. **Required next:**

   Blocking
   1. DB2 DDL: CUSTOMER
      Category: missing source artifact
      Reason: billing-fees change widens STATUS column
      Needed to determine: current column definition
      Retrieve: Zowe > HLQ.PROD.DDL(CUSTOMER)
      Owner: DBA

   Non-blocking
   2. Document: expected rounding for late fee
      Category: stakeholder decision
      Reason: BR-002 section 3.2 ambiguous
      Needed to determine: how the computed amount rounds
      Retrieve: ask the business analyst
      Owner: BA
```

Dependency list and per-dependency labels live in `analysis-index.md` and `programs/ZZBILL01.md`; chat shows counts only.

## What this illustrates

- Progressive loading: only the three references needed by the program's markers were read.
- Dependency reuse: the user is asked per-candidate; the agent does not silently reuse or silently re-read.
- Escalation: parent → child cobol-analysis for the called program; parent → documentation-generation for output.
- Separation: chat has signals and action items; the files hold the enumerations.
