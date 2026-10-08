# Shared template — finding format

Every significant finding uses this five-field structure. Used by every skill that produces findings.

Identical to the production format in `simple-agents/.github/instructions/traceability.instructions.md`. Referenced from `shared/references/evidence-rules.md`.

## Format

```text
Finding: <one-sentence statement of the issue or observation>
Evidence: <reference-block fields, condensed>
Impact: <direct | indirect | potential> — <reason>
Confidence: <label> (<0-100 score>) — <one-line justification>
Recommendation: <action>; state what was not validated
```

## Rules

- **Finding** is a single sentence. Statement of fact (or observation), not a question.
- **Evidence** condenses a reference block of the appropriate domain. For COBOL findings:
  ```text
  Source: ZZPROG1.cbl
  Paragraph: 2100-CALC-AMOUNT
  Line: src:118
  Evidence: "COMPUTE WS-TOTAL = ..."
  ```
  For JCL findings:
  ```text
  JCL: ZZJOB01
  Step: STEP02
  DD: SORTIN
  Evidence: "DSN=HLQ.PROD.CUSTDATA"
  ```
  For DB2, VSAM, CICS, MQ findings, use the respective reference blocks (see each skill's references/).
- **Impact** is one of `direct`, `indirect`, `potential`, always paired with a reason. The reason explains *why* the impact classification applies.
- **Confidence** is `<label> (<score>)` plus a one-line justification. Score is 0–100; label and score bands are in `shared/references/evidence-rules.md`.
- **Recommendation** is an action. If no action was validated, end with `Not validated in the current environment.`

## Example

```text
Finding: ZZPROG1 does not check SQLCODE after the SELECT in 2100-FETCH-CUST, so a `-805` or `-911` would not trigger the error-handling branch.
Evidence:
  Source: ZZPROG1.cbl
  Paragraph: 2100-FETCH-CUST
  Line: src:142
  Evidence: "EXEC SQL SELECT ... FROM CUSTOMER ... END-EXEC."
Impact: direct — SQL failures silently bypass the error path.
Confidence: Confirmed (85) — code read in full; no SQLCODE check present in the paragraph.
Recommendation: Add SQLCODE check after the SELECT, routing non-zero codes to 9000-ERROR. Not validated in the current environment.
```

## When to use the finding format

- Any observation that materially changes impact classification or confidence.
- Any issue the user is likely to act on.
- Any conflict between documentation and code (recorded with both sides).

## When not to use it

- Routine descriptions of program purpose (those go in the per-program file's Purpose section).
- Simple questions answered in chat without producing output.
- Statements that are not findings (e.g., "the program compiles"; "there are three copybooks").

See also:
- `shared/references/evidence-rules.md`
- `shared/templates/required-next-format.md`
