# Consolidation rows and files

The shapes of the files of a document set (Part A of a retro set). `knowledge-consolidation` returns rows in these shapes; `documentation-generation` renders them unchanged. Both read this file, so a shape lives here once.

Field names, headers, labels, status terms and IDs stay English. Quotes stay in the original language of the document, never translated. Narrative prose follows the task language.

## IDs

Never renumbered, reused or deleted; a new one takes the next free number.

| Prefix | Meaning | Created by |
|---|---|---|
| `DOC-nn` | One document in the declared folder | intake |
| `CE-nnn` | One consolidated entry | consolidation |
| `CON-nn` | One disagreement between two documents | consolidation |
| `Q-nn` | One open question, as everywhere | any phase |

## `documents-index.md`

One row per file in the documents folder, including those not analyzed.

| DOC | File | Type | Language | Stated date or version | Development | Group | Members mentioned | Relation | Basis | Status |
|---|---|---|---|---|---|---|---|---|---|---|

- Type: `CTD`, `CFD`, `Application description`, `Procedure`, `Other`, or `Unknown`.
- Development: the task or change the document says it describes, as the text states it, or `Unknown`. Never inferred from a file name.
- Relation: `Part k of N of DOC-nn`, `Version of DOC-nn`, `Copy of DOC-nn`, `Related to DOC-nn`, or `-`. For parts, the whole is the first part.
- Basis: where the relation or the type comes from, with its label: `Inference (90) - declared by the user`, `Inference (85) - stated in the text: "<quote>"`, `Inference (40) - guessed from the file names; Q-nn`. Never `Confirmed`: a document or a user statement supports Inference at most.
- Status: `Unreviewed`, `Selected`, `Excluded`, `Needs confirmation` (an older CTD, until the user confirms it is still correct), `Not analyzed` (not Markdown or plain text; ask for a conversion).
- Members mentioned: identifiers as written in the document, with no check against the inventory.

## `consolidated/<group>.md`

```text
# Group: <name>
Sources, in reading order: DOC-nn, DOC-nn

## Topic: <name>
AI summary - not a quotation. <one or two sentences in the task language> (CE-nnn, CE-nnn)

### CE-nnn
- Quote: <verbatim or near-verbatim excerpt, original language>
- Sources: DOC-nn, section "<heading>", lines <a>-<b>
- Also in: DOC-nn, section "<heading>", lines <a>-<b>   (omit when none)
- Members mentioned: <identifiers, or none>
- Development: <as in the index>
- Status: Carried | Conflict (CON-nn)
- Label: Inference (<score>) - supported only by <DOC-nn>
```

- One topic line, then its entries. The summary line is the only AI-written prose and is always marked.
- A duplicate is one entry with every document under Sources and Also in; none is dropped.
- A section of a source that is not carried over is listed in `consolidation-check.md`, never silently omitted.

## `consolidation-check.md`

```text
# Consolidation check
Group: <name>   Task language: <en|fr>   Date: <YYYY-MM-DD>

| Check | Result | Count | Note |
|---|---|---|---|

| Check | CE | Result | Hit (file:line) | Note |
|---|---|---|---|---|

## Known limits
```

- Checks 1 to 5 as defined in `.github/skills/knowledge-consolidation/references/faithfulness-checks.md`. Result is `Pass`, `Partial` or `Fail`; check 5 is judgement and is labelled Inference.
- Every `Pass` and `Partial` row has a hit: the source file and line the match was found at. A `Fail` row has none.
- Known limits always include: duplicates are detected within a group only; faithfulness is not truth; the check is search-verifiable, not mechanical.

## `conflicts.md` (document against document)

| ID | Topic | Document A says | Document B says | Development and date A / B | Required next |
|---|---|---|---|---|---|

Each side is a short quote with its `DOC-nn` and lines. Neither side is chosen. Document against code rows are added later by the code phases.
