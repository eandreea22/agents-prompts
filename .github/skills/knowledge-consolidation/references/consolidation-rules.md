# knowledge-consolidation - reference: consolidation

Read when consolidating one group. Output shape: `shared/templates/consolidation-rows.md`.

## Scope of a run

- One group, `Selected` documents only. `Needs confirmation`, `Excluded`, `Unreviewed` and `Not analyzed` documents are not read for entries.
- Read the parts of a group in order as one document; the heading numbering that continues across parts is not a new numbering.
- About 1,500 source lines per pass. Over that, split the group by section, say so, and keep one topic list for the group.

## Entries

- An entry is a verbatim or near-verbatim excerpt in the original language. Do not translate it, do not shorten it into your own words, and do not merge two sentences into one.
- Cut an excerpt only at a sentence, table-cell or list-item boundary. A cut that leaves out a qualifier ("except in a dispute") changes the meaning: take the whole sentence.
- Every entry cites its document, section heading and lines. No citation, no entry.
- A table row is one entry per cell statement, never a quote assembled from two cells.
- A document statement is Inference at most; the score is higher when the statement is explicit and stated once without a conflict.

## Topics

- Group entries into topics named from the documents' own headings or terms. Do not invent a taxonomy.
- Each topic opens with one line: `AI summary - not a quotation.` followed by one or two sentences in the task language, citing its entries. The summary says no more than its entries do.
- A member identifier named in an entry goes in `Members mentioned`, as written. Do not normalise it and do not check it against the code.

## Duplicates

- The same information in several documents of the group is one entry. List every document under `Sources` and `Also in`; drop none.
- Only exact or near-exact statements are merged. If two statements differ in a number, a name, a condition or a negation, they are not duplicates: they are a disagreement.

## Disagreements

- Two statements that disagree are both kept, as separate entries marked `Conflict (CON-nn)`, with a row in `conflicts.md`. Neither is chosen and nothing is resolved.
- A later stated date or version may suggest which is newer. Note it as Inference. The user decides.
- Two CTDs of different developments disagreeing about one member are usually a change over time, not an error: cite each with its development and stated date, and leave the current state to the code.

## What is not carried over

Cover pages, tables of contents, revision tables, blank templates and pure formatting may be left out. List each such section in `consolidation-check.md` with its reason. Never leave out a section silently.

## Missing

A part, an annex or a document the text refers to that is not in the folder is a `Required next:` item. Never write an entry from a reference to content that was not read.
