# Example: impact-analysis on a change request

Illustrative walkthrough with synthetic names. Read-only: the skill answers in chat and writes no files.

## Request

```text
CR-2026-089: widen CUST-STATUS from PIC X to PIC XX. What is affected?
```

## Workspace (synthetic)

```text
programs/ZZBILL01.cbl
programs/ZZREPT02.cbl
copybooks/ZZCUST01.cpy
documents/CR-2026-089-cust-status-widening.md
```

No prior analysis. No JCL and no DDL in the workspace.

## Skill execution (abridged)

1. Interpret: widen the CUST-STATUS field in copybook ZZCUST01 from 1 to 2 bytes.
2. Entry artifacts: copybook `ZZCUST01` (defines `ZZ-CUST-STATUS`, typed by content: 05 levels with PIC, no PROCEDURE DIVISION) and document `CR-2026-089`.
3. Reverse lookups, from the "Reverse lookups" section of `shared/references/dependency-search.md`:
   - `COPY ZZCUST01` found in ZZBILL01 and ZZREPT02.
   - The CR names job ZZBILJOB as running the billing step; ZZBILJOB is not in the workspace.
   - Coverage: all workspace sources searched; other users outside the workspace are `Unknown`.
4. Usage check: ZZBILL01 moves `ZZ-CUST-STATUS` to `WS-STATUS-OUT PIC X` (line 118). ZZREPT02 uses only `ZZ-CUST-ID` and `ZZ-CUST-NAME`.
5. Classify with `.github/skills/impact-analysis/references/impact-classes.md`.
6. Build the chain with `.github/skills/impact-analysis/references/dependency-trace.md`.

## Chat answer (abridged)

```text
Change: widen CUST-STATUS (copybook ZZCUST01) from PIC X to PIC XX, per CR-2026-089.
Coverage: workspace programs and copybooks searched; JCL, DDL and sources outside the workspace: Unknown.

| # | Artifact     | Type     | Class     | Reason                                                     | Label          |
|---|--------------|----------|-----------|------------------------------------------------------------|----------------|
| 1 | ZZCUST01     | copybook | direct    | CUST-STATUS widened                                        | Confirmed      |
| 2 | ZZBILL01     | program  | direct    | MOVE to WS-STATUS-OUT PIC X at line 118 truncates          | Confirmed      |
| 3 | ZZREPT02     | program  | indirect  | includes ZZCUST01, no STATUS reference; recompile only     | Inference (75) |
| 4 | CUSTOMER     | DB2 table| direct    | STATUS column widened per CR section 2; no DDL read        | Inference (80) |
| 5 | ZZBILJOB     | job      | potential | named in CR; JCL not in workspace                          | Unknown        |

Chain:
| Req    | Document          | Program  | Copybook | Data            | Interface | JCL/PROC | Label          | Evidence / gap        |
|--------|-------------------|----------|----------|-----------------|-----------|----------|----------------|-----------------------|
| REQ-01 | CR-2026-089 sec 2 | ZZBILL01 | ZZCUST01 | CUSTOMER.STATUS | -         | Unknown  | Confirmed      | ZZBILL01 line 118     |
| REQ-01 | CR-2026-089 sec 2 | ZZREPT02 | ZZCUST01 | -               | -         | Unknown  | Inference (75) | recompile only        |

Finding: ZZBILL01 truncates the widened status.
Evidence:
  Program: ZZBILL01
  Paragraph: 2100-SET-STATUS
  Evidence: "MOVE ZZ-CUST-STATUS TO WS-STATUS-OUT"
Impact: direct - the second status byte is lost in the billing output.
Confidence: Confirmed (85) - source read; WS-STATUS-OUT is PIC X.
Recommendation: widen WS-STATUS-OUT to PIC XX.
Not validated in the current environment.

Required next:
Blocking
1. Download: DDL for table CUSTOMER - confirms the STATUS column type.
2. Download: JCL ZZBILJOB - confirms or reclassifies it as indirect.
Non-blocking
3. Document: list of valid 2-byte status values (CR section 2 is ambiguous).

Suggested next: documentation-generation - write impact.md and traceability.md if you want this saved.
```

## What this illustrates

- Reverse lookups come from the shared dependency-search reference; this skill is their only user.
- One class per artifact with its own reason, not "everything that includes the copybook is affected".
- Labels separate source evidence (Confirmed), document evidence (Inference), and missing artifacts (Unknown).
- Every `potential` artifact has a `Required next:` entry.
