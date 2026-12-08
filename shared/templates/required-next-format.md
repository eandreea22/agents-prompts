# Shared template - Required next format

Every analysis that has gaps ends with a `Required next:` block in chat. When files are written (documentation-generation only), the block is mirrored in `analysis-index.md`, or in `06_open_questions.md` for a project set. Read before writing `Required next:`.

## Full format

```text
Required next:

Blocking
1. <Type>: <name>
   Category: <missing source artifact | missing documentation | dependency question | stakeholder decision | environment/runtime question>
   Reason: <where it is referenced, or why it matters>
   Needed to determine: <the conclusion it unlocks>
   Retrieve: <dataset/member or Zowe path if visible; otherwise `Unknown - To be confirmed`>
   Owner: <developer | BA | DBA | ... | Unknown>

Non-blocking
2. ...
```

## Fields

- **Type:** `COBOL`, `Copybook`, `JCL`, `PROC`, `DB2`, `VSAM`, `CICS`, `MQ`, `Document`, `Decision`. Do not invent types.
- **Category:** exactly one of the five values; pick the closest, do not combine or invent.
- **Reason:** where the item is referenced or why its absence matters (for example "called from ZZBILL01 / 2100-CALC-AMOUNT").
- **Needed to determine:** the specific conclusion that cannot be reached without it (for example "whether ZZREPT02 uses the changed field").
- **Retrieve:** the dataset/member or Zowe path only if visible in the workspace or stated by the user; otherwise `Unknown - To be confirmed`. Never invent a library name. For members in a Zowe data-set folder, see `shared/references/workspace-inputs.md`.
- **Owner:** only if inferable (for example DBA for DDL, BA for business rules); otherwise `Unknown`.

## Blocking vs Non-blocking

- **Blocking:** without the item, no Confirmed or Inference conclusion can be reached on an in-scope question.
- **Non-blocking:** every other item; it improves confidence or completeness.
- Err on the side of Non-blocking. Blocking means "I cannot finish".

## Numbering

- **Non-project runs:** continuous numbering `1`, `2`, ...; Blocking first, then Non-blocking. A re-run restarts at `1`.
- **Project set** (`Set type: project` in `analysis-index.md`): stable `Q-nn` IDs replace the sequential numbers. Never renumbered; new items get the next free number; resolved items change Status instead of being deleted.

## Where it appears

- **Chat answer:** always, if gaps exist. Blocking items in full. When a file was written, Non-blocking items may be given as a count plus "see analysis-index.md".
- **`analysis-index.md`:** the full register (Blocking and Non-blocking) under `## Required next`.
- **Project set:** the full register in `06_open_questions.md`; chat and the index list Blocking items only, give the Non-blocking count, and point to `06_open_questions.md`.

## Minimum format (chat only, no files written)

```text
Required next:

Blocking
1. <Type>: <name>
   Reason: <where it is referenced, or why it matters>
   Needed to determine: <the conclusion it unlocks>

Non-blocking
2. ...
```

Use the minimum format only when nothing was written. If any file was created, use the full format.

## Project-set Q-nn body

Each item in `06_open_questions.md` extends the full fields:

```text
Q-nn [Blocking | Non-blocking]
<full Required next fields>
Status: Open | Answered | Obsolete
Answer: <filled by the user on re-run>
Date: YYYY-MM-DD (raised) / YYYY-MM-DD (answered)
```

The user writes answers in `Answer:`. On the next run, documentation-generation reads this file first and applies the answers.

## Never request

- IBM-supplied or system members (list in `shared/references/no-fabrication.md`).
- Items already in the Sources table or already analyzed.
- Items resolved in an earlier entry; mark those `Answered` and move on.

## Example

```text
Required next:

Blocking
1. COBOL: ZZRATE02
   Category: missing source artifact
   Reason: called from ZZBILL01 / 2100-CALC-AMOUNT
   Needed to determine: rate lookup and return-code behavior
   Retrieve: Zowe Explorer > Data Sets > <library>(ZZRATE02) (library Unknown - To be confirmed); add the data set to the workspace or download the member
   Owner: developer

Non-blocking
2. Document: billing fee rules
   Category: stakeholder decision
   Reason: specification section 3.2 does not define rounding
   Needed to determine: expected rounding of the late fee
   Retrieve: ask the business analyst
   Owner: BA
```
