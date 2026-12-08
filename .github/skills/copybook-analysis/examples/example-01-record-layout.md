# Example: copybook-analysis on a customer-record copybook

Illustrative walkthrough with synthetic `ZZ` names. Reference material only; `.github/skills/copybook-analysis/SKILL.md` and its references are authoritative.

## Request

```
What is the layout of ZZCUST01?
```

## Copybook source (abbreviated)

```cobol
      *----------------------------------------------
      * ZZCUST01 - customer master record
      *----------------------------------------------
       01  ZZ-CUST-REC.
           05  ZZ-CUST-ID         PIC X(10).
           05  ZZ-CUST-NAME       PIC X(30).
           05  ZZ-CUST-STATUS     PIC X.
               88  ZZ-CUST-ACTIVE   VALUE 'A'.
               88  ZZ-CUST-INACT    VALUE 'I'.
               88  ZZ-CUST-SUSP     VALUE 'S'.
           05  ZZ-CUST-BALANCE    PIC S9(9)V99 COMP-3.
           05  ZZ-CUST-FLAGS      PIC X(04).
           05  ZZ-CUST-RESERVED   PIC X(10).
```

## Skill execution (abridged)

1. **Locate and read** `programs/ZZCUST01.cpy`. 01/05 levels with PIC, no PROCEDURE DIVISION: it is a copybook.
2. **Read** `.github/skills/copybook-analysis/references/layout-rules.md`.
3. **Enumerate** one record, six fields, three 88-levels. All sizes derivable: total 61 bytes.
4. **DCLGEN:** no `EXEC SQL DECLARE`, so `shared/checklists/db2.md` is not read.
5. **Risky constructs:** none (no REDEFINES, no OCCURS DEPENDING ON). RESERVED has unknown semantics.
6. **Nested COPY:** none.
7. **No search for including programs.** That question belongs to impact-analysis.

No files are written.

## Chat answer (abridged)

```
1. Copybook: ZZCUST01 - record layout. Source read in full.
2. Purpose: customer master record (identity, status, balance, reserved space). Confirmed.
3. Layout: ZZ-CUST-REC (offsets from 1)
   | Field | Level | PIC | Usage | Offset | Bytes | Label |
   | ZZ-CUST-ID | 05 | X(10) | DISPLAY | 1 | 10 | Confirmed |
   | ZZ-CUST-NAME | 05 | X(30) | DISPLAY | 11 | 30 | Confirmed |
   | ZZ-CUST-STATUS | 05 | X | DISPLAY | 41 | 1 | Confirmed |
   | ZZ-CUST-BALANCE | 05 | S9(9)V99 | COMP-3 | 42 | 6 | Confirmed |
   | ZZ-CUST-FLAGS | 05 | X(04) | DISPLAY | 48 | 4 | Confirmed |
   | ZZ-CUST-RESERVED | 05 | X(10) | DISPLAY | 52 | 10 | Confirmed |
   Total: 61 bytes. Confirmed.
4. 88-levels: ZZ-CUST-STATUS: ACTIVE 'A', INACT 'I', SUSP 'S'. Confirmed.
   Risky constructs: none. FLAGS meaning: Inference (40) - name only. RESERVED meaning: Unknown - To be confirmed.
5. Nested COPY: None.
6. Findings: none.
7. Confidence: Confirmed (90/100) - full source read; field semantics partly undocumented.
8. Required next: None.

Suggested next: impact-analysis - to find which programs include ZZCUST01 before changing the layout.
```

## What this illustrates

- Layout facts visible in the source are Confirmed; meanings suggested only by names are Inference.
- The skill does not list including programs; it suggests impact-analysis instead.
- Read-only: no `copybooks/ZZCUST01.md` is written; documentation-generation does that when asked.
