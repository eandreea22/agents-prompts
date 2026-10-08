# documentation-generation — skill reference: Required next format

Operational guidance for rendering `Required next:` in chat and in files. The pure format spec is in `../../../shared/templates/required-next-format.md`; this reference adds the operational wrinkles that only the documentation-generation skill handles.

## Where it appears

- **Chat answer** — always, if gaps exist. Blocking entries in full. Non-blocking entries as a count + "see analysis-index.md".
- **`analysis-index.md`** — the full register (Blocking + Non-blocking), under the `## Required next` section.
- **Project set** — the full register in `06_open_questions.md` with `Q-nn` IDs; the index lists only Blocking items and links to `06_open_questions.md` for the rest.

## Numbering

- **Non-project runs:** continuous numbering `1`, `2`, … Blocking first. New items on a re-run restart at `1`.
- **Project runs:** stable `Q-nn` IDs. Never renumbered. New items get the next free number. Resolved items transition to Status `Answered` or `Obsolete`.

## Fields

```text
<N>. <Type>: <name>
   Category: <missing source artifact | missing documentation | dependency question | stakeholder decision | environment/runtime question>
   Reason: <where it is referenced, or why it matters>
   Needed to determine: <the conclusion it unlocks>
   Retrieve: <dataset/member or Zowe path if visible; otherwise `Unknown - To be confirmed`>
   Owner: <developer | BA | DBA | ... | Unknown>
```

### Type

- `COBOL`, `Copybook`, `JCL`, `PROC`, `DB2`, `VSAM`, `CICS`, `MQ`, `Document`, `Decision`.
- Do not invent new types.

### Category

- Exactly one of the five values. Pick the closest; do not combine.

### Reason

- Where the artifact is referenced or why its absence matters.
- Example: "called from ZZBILL01 / 2100-CALC-AMOUNT" or "widening STATUS column affects the join at ZZBILL01 src:187".

### Needed to determine

- The specific conclusion the agent cannot reach without this item.
- Example: "rate lookup and return-code behavior" or "whether ZZREPT02 uses the changed field".

### Retrieve

- Name the dataset/member or Zowe path **only** if visible or stated by the user.
- Otherwise `Unknown - To be confirmed`.
- **Never invent** a library name.

### Owner

- Suggest only if inferable (e.g., "DBA" for DDL; "BA" for stakeholder decisions on business rules).
- Otherwise `Unknown`.

## Classification into Blocking vs. Non-blocking

- **Blocking** — without the item, no Confirmed or Inference conclusion can be reached on an in-scope question.
- **Non-blocking** — every other item. Improves confidence or completeness.

Err on the side of Non-blocking. Blocking should mean "I cannot finish".

## Never request

- IBM-supplied or system members (see `../../../shared/references/no-fabrication.md` for the list).
- Items already in the Sources table.
- Items that were resolved in a prior Required next entry; mark those `Answered` and move on.

## Project-set `Q-nn` body

Each `Q-nn` in `06_open_questions.md` extends the above with:

```text
Q-nn [Blocking | Non-blocking]
<full Required next fields>
Status: Open | Answered | Obsolete
Answer: <filled by the user on re-run>
Date: YYYY-MM-DD (raised) / YYYY-MM-DD (answered)
```

The user writes answers in the `Answer:` field. On the next run, documentation-generation reads this file first and applies the answers.

See also:
- `../../../shared/templates/required-next-format.md`
- `output-structure.md`
- `provenance.md`
