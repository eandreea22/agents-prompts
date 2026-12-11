# knowledge-consolidation - reference: intake and relations

Read at intake. Output shape: `shared/templates/consolidation-rows.md`.

## What the user declares

The company's own markers for a part of a document are not known, so the user tells the AI which documents are what. A declaration may come in the prompt or as the answer to a `Q-nn`:

```text
Document roles:
- <file> = CTD, development <name>
- <file> = part 2 of <file>
- <file> = copy of <file>
- <file> = version of <file>, newer
- <file> = application description
```

A declared role is a user statement: `Inference (90) - declared by the user`, no question raised. A declaration naming a file that is not in the folder is not applied: list it under `Required next:`.

## Order of evidence

1. A declared role.
2. A statement in the text itself, for example a title that says part 2 of 3, section numbers that continue from the previous file, a stated version, or "replaces" another document. Quote it in the Basis column. Score 75-90.
3. A guess from file names or from content overlap. Score 45 or less, and raise a `Q-nn` for the user. Never decided silently.

The patterns above are generic cues, not the company's. Say so when the basis is a cue. Do not present a pattern as a company convention.

## Type

Type by content, not by file name: the first 60 lines and the headings. `CTD` and `CFD` when the document names itself so or says it is a design document of that kind. A technical or functional design that does not name itself: `Other`, with `To be confirmed`. Do not expand an abbreviation the document does not expand.

## Relations

- **Part of.** A continuation, read in order as one document. The first part is the whole. A part whose number is missing, or a stated "of N" with fewer than N found, is a Blocking `Required next:` item. Never fill the gap.
- **Version of.** A superseded candidate. A later stated date or version suggests which is newer; that is Inference, and the user decides which is current.
- **Copy of.** Intake reads only the top of a document, so a copy is a guess unless declared. Record `Related to` with a possible-copy note and a `Q-nn`; consolidation then finds identical entries and merges them with every source kept.
- **Related to.** The same development or the same members, no stronger relation.

## Group

A group is the set of documents consolidated together: a whole and its parts, plus the versions, copies and related documents of the same development and type. Keep parts of one whole in one group. Name the group by its development, as stated. Prefer groups of about 1,500 source lines or less. A duplicate stated in two different groups is not detected; that is a stated limit.

## Status

- A document of type `CTD` is `Needs confirmation`: it describes a past development that later tasks may have changed. Not used until the user confirms, by answering a `Q-nn`, that it is still correct. It then becomes `Selected`, still Inference, never Confirmed.
- A `ctd.md` written by this toolkit sits beside an `analysis-index.md` with `Set type: ctd`. Treat it as any other CTD.
- `Document use: check` stops after intake; the comparison with the code happens later. `Document use: none` does no document work: say so and stop.
- All other documents start `Unreviewed`. Selecting and excluding are the user's decisions at checkpoint 1.

## Checkpoint 1

After intake the user confirms the relations and groups, selects the documents to use, excludes outdated ones, and answers every `Q-nn`. Consolidation does not start before that.
