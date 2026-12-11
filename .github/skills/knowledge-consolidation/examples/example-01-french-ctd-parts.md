# Example: a two-part CTD and a copy (synthetic)

Invented documents, for illustration only. `CUSTBAT` is a sample member.

## Request

```text
/consolidate-documents docs-in/   Document language: fr   Task language: English
Document roles:
- ctd-clients-2.md = part 2 of ctd-clients-1.md
```

## Intake answer (excerpt)

Task language: English. Document language: fr. Document use: guide. Phase: intake.

| DOC | File | Type | Language | Stated date or version | Development | Group | Members mentioned | Relation | Basis | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| DOC-01 | ctd-clients-1.md | CTD | fr | v1.2 | Unknown | G1 | CUSTBAT | Part 1 of 2 of DOC-01 | Inference (90) - declared by the user | Needs confirmation |
| DOC-02 | ctd-clients-2.md | CTD | fr | v1.2 | Unknown | G1 | CUSTBAT | Part 2 of 2 of DOC-01 | Inference (90) - declared by the user | Needs confirmation |
| DOC-03 | ctd-clients-copie.md | CTD | fr | v1.2 | Unknown | G1 | CUSTBAT | Related to DOC-01 (possible copy) | Inference (40) - same title and version; Q-02 | Needs confirmation |
| DOC-04 | schema.xlsx | Unknown | - | - | Unknown | - | - | - | - | Not analyzed |

Counts: 4 documents; 3 Needs confirmation; 1 Not analyzed.

Required next:
- Blocking, Q-01: DOC-01 to DOC-03 are CTDs and describe a past development. Confirm each is still correct, or exclude it. Needed to determine: whether they may guide the explanation of members.
- Blocking, Q-02: is `ctd-clients-copie.md` a copy of `ctd-clients-1.md`, or a different document?
- Non-blocking: `schema.xlsx` is not Markdown or plain text; provide a conversion. Nothing is claimed about its content.

Suggested next: documentation-generation - write these files

## Why

- The part relation was declared, so no question was raised for it; the possible copy was only a guess from the title, so it raised Q-02.
- The three CTDs wait for the user. Consolidation does not start before checkpoint 1.
- Nothing in the text said which development the CTDs describe, so Development stays `Unknown`: it is never taken from a file name.
