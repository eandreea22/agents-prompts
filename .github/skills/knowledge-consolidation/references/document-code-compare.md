# knowledge-consolidation - reference: documents against code

Read for the compare phase (B6 of a retro set). Row shape: the code rows of `conflicts.md` in `shared/templates/retro-code-rows.md`.

## What is compared

- The input is the consolidated entries that name a member (`documents-map.md`), the stored edge rows, and the source lines they cite. The documents themselves are read again only in `Document use: check`, where there is no consolidated set.
- Compare a statement only when the code or the stored edges can settle it: which job runs which program, a disposition, a dataset or table written or read, a return code, a called member, a frequency stated in a comment. Anything else is `not checkable` and is reported as such, never as agreement.
- Read the code lines the edge cites before writing the row. A row without a code citation is not allowed.

## Verdicts

- **Agrees:** the code line supports the statement. Record it in the member's `Document says` line with the code citation; the label of the statement stays Inference, the code part is Confirmed.
- **Conflict:** the code says otherwise. Write a `document against code` row: the document side (its `CE-nnn`, quote and lines) and the code side (file and line). The code describes current behaviour; the document claim stays Inference. Neither side is chosen.
- **Not checkable:** record the statement once, with the reason.
- **Named but absent:** a member named in a document that is not in the inventory is a `Required next:` item; it never creates an inventory row.

## Cautions

- A frequency or schedule is not in JCL. A comment that states one is Inference, so a conflict between a document and a comment is a conflict between two Inferences: say so, and the scheduler definition is the missing evidence.
- Two documents that disagree with each other stay `document against document`; the code may side with one of them, and the row says which, without deleting the other.
- Older CTDs describe a past development: a difference from the code is often a change over time, not an error. Cite the development and the date.
- Faithfulness is not truth: a document claim that agrees with the code is still a claim about the code at the time of this run.
