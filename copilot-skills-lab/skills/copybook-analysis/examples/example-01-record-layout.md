# Example: copybook-analysis on a customer-record copybook

Illustrative walkthrough. Synthetic names.

## Request

Activated by `cobol-analysis` while analyzing ZZBILL01, which has `COPY ZZCUST01` in WORKING-STORAGE. The user approved escalating to copybook-analysis for ZZCUST01.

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

1. **copybook-analysis/SKILL.md loads.**
2. **Load `references/layout-rules.md`.**
3. **Enumerate the record:**
   - 01-level `ZZ-CUST-REC`.
   - Fields: ID (10), NAME (30), STATUS (1), BALANCE (6 bytes packed, S9(9)V99), FLAGS (4), RESERVED (10). Total 61 bytes.
   - 88 condition names on STATUS: ACTIVE / INACT / SUSP.
4. **Flag risk:** none in this copybook (no REDEFINES, no OCCURS DEPENDING ON). The RESERVED field is suspicious — note it as "available for future extension; current semantics unknown".
5. **Load `references/dependent-tracking.md`.**
6. **Text-search workspace for `COPY ZZCUST01`:**
   - `programs/ZZBILL01.cbl` — WORKING-STORAGE.
   - `programs/ZZREPT02.cbl` — LINKAGE.
   - `programs/ZZARCH01.cbl` — FILE SECTION (file I/O).
7. **Classify dependents** (requires reading each dependent to determine field usage):
   - ZZBILL01 uses `ZZ-CUST-ID`, `ZZ-CUST-STATUS`, `ZZ-CUST-BALANCE` → direct for status/balance changes.
   - ZZREPT02 uses `ZZ-CUST-ID`, `ZZ-CUST-NAME` → indirect (does not read status or balance).
   - ZZARCH01 reads the full record for file I/O → direct for any layout change.
8. **Escalate to `documentation-generation`** to write `programs/ZZCUST01.md`.

## Output chat lines (abridged)

```
3. **Dependencies:** 3 found locally (ZZBILL01, ZZREPT02, ZZARCH01), 0 not available (details in programs/ZZCUST01.md).
```

## Output file (abridged)

`programs/ZZCUST01.md`:

```markdown
# ZZCUST01 (copybook)

## Purpose
Customer master record layout. Includes identity, status (with
88-condition names ACTIVE/INACT/SUSP), outstanding balance,
and reserved space. Confirmed.

## Record layouts
### ZZ-CUST-REC (61 bytes)
| Field | Level | PIC | Bytes | Notes |
|---|---|---|---|---|
| ZZ-CUST-ID | 05 | X(10) | 10 | Confirmed |
| ZZ-CUST-NAME | 05 | X(30) | 30 | Confirmed |
| ZZ-CUST-STATUS | 05 | X | 1 | 88 condition names: ACTIVE 'A', INACT 'I', SUSP 'S'. Confirmed |
| ZZ-CUST-BALANCE | 05 | S9(9)V99 COMP-3 | 6 | Packed decimal. Confirmed |
| ZZ-CUST-FLAGS | 05 | X(04) | 4 | Semantics not documented. Inference (40) — field name suggests flags; no code reference. |
| ZZ-CUST-RESERVED | 05 | X(10) | 10 | Available for extension. Unknown (not analyzed) |

## Dependents
| Program | Where | Fields used | Classification | Label |
|---|---|---|---|---|
| ZZBILL01 | WORKING-STORAGE | ID, STATUS, BALANCE | direct | Confirmed |
| ZZREPT02 | LINKAGE | ID, NAME | indirect | Inference (70) — read sections 2000, 3000 only |
| ZZARCH01 | FILE SECTION | all (record I/O) | direct | Confirmed |

Dependents outside the workspace are not analyzed.
```

## What this illustrates

- Small SKILL.md + a dedicated layout reference + a dependent-tracking reference.
- Confirmed vs. Inference per field: BALANCE is Confirmed (visible in source), FLAGS is Inference (name suggests but no code reference).
- Dependent classification: each program's class derives from which fields it actually uses, not from presence of `COPY` alone.
