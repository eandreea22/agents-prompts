# Template: finding block

Five-field structure for significant findings. The authoritative format is in `../../../shared/templates/finding-format.md`; this is the local copy used by `documentation-generation` when rendering.

```text
Finding: <one-sentence statement of the issue or observation>
Evidence:
  <reference block for the appropriate domain — COBOL / JCL / Copybook / DB2 / VSAM / CICS / MQ>
Impact: <direct | indirect | potential> — <reason>
Confidence: <label> (<0-100 score>) — <one-line justification>
Recommendation: <action>; state what was not validated
```

## When to use

- Any observation that materially changes impact classification or confidence.
- Any issue the user is likely to act on.
- Any documentation/code conflict (record both sides).

## When not to use

- Routine descriptions of program purpose (go in the per-program file's Purpose section).
- Simple questions answered in chat.
- Statements that are not findings ("the program compiles"; "there are three copybooks").

## Example

```text
Finding: ZZPROG1 does not check SQLCODE after the INSERT in 2200-SAVE-CUST; a -803 (duplicate key) is silently ignored.
Evidence:
  Source: ZZPROG1.cbl
  Paragraph: 2200-SAVE-CUST
  Line: src:187
  Evidence: "EXEC SQL INSERT INTO CUSTOMER (...) VALUES (...) END-EXEC."
Impact: direct — silent duplicate-key failures.
Confidence: Confirmed (90) — code read; no SQLCODE test after the INSERT.
Recommendation: add SQLCODE check branching to 9000-ERROR on non-zero. Not validated in the current environment.
```

## Where findings live

- **Per-program/per-job files** under `Observations and risks`.
- **`analysis-index.md`** under `Findings` for significant cross-artifact findings.
- **Not in chat** unless `Required next:` references the finding. Chat gets counts and signals; the files hold the detail.

See also:
- `../../../shared/templates/finding-format.md`
- `analysis-index.template.md`
- `../references/provenance.md`
