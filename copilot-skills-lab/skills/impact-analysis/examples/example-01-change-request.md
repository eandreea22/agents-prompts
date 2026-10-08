# Example: impact-analysis on a change request

Illustrative walkthrough. Synthetic names.

## Request

```
/impact-analysis CR-2026-089: widen CUST-STATUS from PIC X to PIC XX
```

## Workspace

```
programs/
  ZZBILL01.cbl
  ZZREPT02.cbl
  ZZCUST01.cpy
documents/
  CR-2026-089-cust-status-widening.md
analysis/
  (empty)
```

No prior analysis.

## Skill execution (abridged)

1. **impact-analysis/SKILL.md loads.**
2. **Interpret the change:** widen CUST-STATUS field from 1 to 2 characters.
3. **Identify entry artifact:** `ZZCUST01` (copybook definition of CUST-STATUS). Also `CR-2026-089` document.
4. **Load `references/impact-classes.md`** and `references/dependency-trace.md`.
5. **Discover dependencies one level:**
   - `ZZCUST01` is referenced by `ZZBILL01` and `ZZREPT02` (grep found).
   - `ZZBILL01` uses `ZZ-CUST-STATUS` (based on text search of ZZBILL01 — one occurrence at `2100-SET-STATUS`).
   - `ZZREPT02` uses `ZZ-CUST-ID` and `ZZ-CUST-NAME`; does not reference `ZZ-CUST-STATUS`.
   - `DB2.CUSTOMER.STATUS` — mentioned in CR-2026-089 §2 as "widened in parallel"; no DDL in workspace.
6. **Classify each artifact:**

| # | Artifact | Class | Reason | Label |
|---|---|---|---|---|
| 1 | ZZCUST01 | direct | STATUS field widened | Confirmed |
| 2 | ZZBILL01 | direct | MOVE from CUST-STATUS to WS-STATUS-OUT at src:118; destination too narrow | Confirmed |
| 3 | ZZREPT02 | indirect | Uses ZZCUST01 but not STATUS; recompile needed | Inference (75) |
| 4 | DB2 CUSTOMER | direct | STATUS column widened per CR §2 | Inference (85) — document; no DDL read |
| 5 | ZZBILJOB | potential | Mentioned in CR; JCL not in workspace | Unknown |

7. **Build the chain:**

| Req | Document | Program | Copybook | Data | Interface | JCL | Task | Label | Evidence / gap |
|---|---|---|---|---|---|---|---|---|---|
| REQ-01 | CR-2026-089 §2 | ZZBILL01 | ZZCUST01 | DB2.CUSTOMER.STATUS | - | Unknown | TSK-01 | Confirmed | ZZBILL01 src:118 |
| REQ-01 | CR-2026-089 §4 | ZZREPT02 | ZZCUST01 | - | - | Unknown | TSK-02 | Inference (75) | Recompile only |

8. **Findings:** two significant findings — one for the move-truncation risk in ZZBILL01, one for the missing JCL.

9. **Required next:**
   - Blocking: DDL for `CUSTOMER` (to confirm the STATUS column type).
   - Blocking: `ZZBILJOB` JCL (to confirm or reclassify as indirect).
   - Non-blocking: Document on expected 2-char STATUS values (ambiguous in CR §2).

10. **Return** classification + chain to `documentation-generation` for writing.

## Output file (abridged)

In `analysis-index.md`:

```markdown
## Impact classification
| # | Artifact | Class | Reason | Label |
|---|---|---|---|---|
| 1 | ZZCUST01 | direct | STATUS field widened | Confirmed |
| 2 | ZZBILL01 | direct | MOVE at src:118; destination too narrow | Confirmed |
| 3 | ZZREPT02 | indirect | Includes ZZCUST01; recompile only | Inference (75) |
| 4 | DB2 CUSTOMER | direct | DDL change per CR §2 | Inference (85) |
| 5 | ZZBILJOB | potential | JCL not in workspace | Unknown |
```

## What this illustrates

- Entry artifact is the copybook; the chain fans out to programs, DB2, and JCL.
- Classifications are per-artifact and per-reason, not blanket "everything that includes the copybook is affected".
- Labels distinguish Confirmed (from source) from Inference (from document) from Unknown (not in workspace).
- Potential entries always correspond to Required next — the agent asks for what it needs to reclassify.
