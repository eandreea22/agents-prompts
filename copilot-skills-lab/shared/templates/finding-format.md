# Shared template - finding format and reference blocks

Every significant finding uses the five-field structure below, and every citation uses the reference block of its domain. Used by every skill that cites evidence or reports findings. Labels and score bands: `shared/references/evidence-rules.md`.

## Finding format

```text
Finding: <one-sentence statement of the issue or observation>
Evidence:
  <reference block for the domain - COBOL / JCL / Copybook / DB2 / VSAM / CICS / MQ>
Impact: <direct | indirect | potential> - <reason>
Confidence: <label> (<0-100 score>) - <one-line justification>
Recommendation: <action>; state what was not validated
```

## Rules

- **Finding** is a single sentence: a statement of fact or observation, not a question.
- **Evidence** is the domain reference block, condensed to the fields that apply.
- **Impact** is `direct`, `indirect`, or `potential`, always with the reason it applies.
- **Confidence** is `<label> (<score>)` plus a one-line justification.
- **Recommendation** is an action, separated from analysis. If nothing was validated, end with `Not validated in the current environment.`

## Reference blocks

Use the block that matches the artifact. Omit a field that does not apply; write `Unknown` for one that applies but is not visible. `Line:` is optional: `src:<n>` for raw source, `md:<n>` only for a Markdown copy, and only after checking that line.

```text
Source: <file read>              (COBOL)
Paragraph: <name>                (or Section:, Division:)
Line: src:<n>
Evidence: <quoted statement>

JCL: <job>                       (or PROC:)
Step: <step>
DD: <ddname>
Evidence: <quoted statement>

Copybook: <name>
Included by: <program> / <division or section> (COPY statement)
Field: <field and PIC>
Evidence: <quoted statement>

DB2: <schema.table or view>
Accessed by: <program> / <paragraph>
Operation: <SELECT | INSERT | UPDATE | DELETE | cursor name>
Evidence: <quoted statement>

VSAM: <dataset>                  (or sequential dataset)
Accessed by: <program> / FD <file>, JCL <job> / <step> / DD <ddname>
Organization: <KSDS | ESDS | RRDS | sequential>  (only if visible)
Evidence: <quoted statement>

CICS: transaction <id> / program <name>
Command: <LINK | XCTL | START | READ | SEND MAP | ...>
Location: <program> / <paragraph>
Evidence: <quoted statement>

MQ: queue <name or variable holding it>
Operation: <MQOPEN | MQPUT | MQGET | ...>
Location: <program> / <paragraph>
Evidence: <quoted statement>
```

If a resource name comes from a variable or a JCL symbolic whose value is not visible, cite the variable and write the resolved name as `Unknown - To be confirmed`. `Included by:` is filled only from evidence actually read (an includer found by a reverse lookup); otherwise omit it.

## Example

```text
Finding: ZZPROG1 does not check SQLCODE after the SELECT in 2100-FETCH-CUST, so a -805 or -911 would not reach the error-handling branch.
Evidence:
  Source: ZZPROG1.cbl
  Paragraph: 2100-FETCH-CUST
  Line: src:142
  Evidence: "EXEC SQL SELECT ... FROM CUSTOMER ... END-EXEC."
Impact: direct - SQL failures silently bypass the error path.
Confidence: Confirmed (85) - code read in full; no SQLCODE check in the paragraph.
Recommendation: add an SQLCODE check after the SELECT, routing non-zero codes to 9000-ERROR. Not validated in the current environment.
```

Domain examples: `shared/checklists/db2.md`, `shared/checklists/cics.md`, `shared/checklists/mq.md`.

## When to use

- Any observation that materially changes impact classification or confidence.
- Any issue the user is likely to act on.
- Any conflict between documentation and code (record both sides).

## When not to use

- Routine descriptions of program purpose (they go in the Purpose section).
- Simple questions answered in chat without producing output.
- Statements that are not findings ("the program compiles"; "there are three copybooks").

## Where findings live

- In chat: the significant findings, or counts plus the most important one when many.
- In written files (documentation-generation only): per-program, per-copybook, and per-job files under `Observations and risks`; cross-artifact findings in `analysis-index.md` under `Findings`.
