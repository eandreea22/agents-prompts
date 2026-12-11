# knowledge-consolidation - reference: faithfulness checks

Read when checking one group. Output shape: `shared/templates/consolidation-rows.md`.

**The check is search-verifiable, not mechanical.** No script runs here: the model performs each search and could claim a hit it never got. So before recording a hit, re-read the cited lines; record the file and line of every `Pass` and `Partial`; a person can spot-check any row.

**Faithfulness is not truth.** The check shows the consolidated set matches its sources, not that the sources are right. A stale document can be carried over perfectly and still be wrong. Truth comes from the code and from the user.

## Checks

1. Every entry has a source: a document, a section and lines.
2. Every quoted fragment is found in the source it cites, with the outcome defined below.
3. Nothing was lost: every section of every source is represented, or listed as not carried over with a reason.
4. Duplicates were merged without losing a source, and every disagreement is listed in `conflicts.md`.
5. A sample, max(10, 5%) of the entries, is read to see that an entry claims no more than its quote. This is judgement: its result is Inference.

Checks 1 to 4 run over every entry. More than 2% failing: redo the affected topics and double the sample. Where subagents are available, check 5 runs in a separate pass from the consolidation it checks; otherwise say it ran in the same context.

## Comparing a quote with its source (check 2)

The stored quote is never altered; only the comparison is normalised.

**Normalised on both sides before comparing:**
- the no-break space (U+00A0) and the narrow no-break space (U+202F) become a space; every run of whitespace, line breaks included, becomes one space;
- curly apostrophes become the straight one;
- `«`, `»` and the curly double quotes become the straight double quote, with no space just inside the guillemets;
- there is no space before `;` `:` `!` `?`;
- emphasis and code marks (`*`, the backtick) and a leading heading, quote or list marker are removed. `_` is not markup: it is part of identifiers such as `CUST_STATUS`;
- a table pipe is a cell boundary and is not ignored. Ignoring it would let a quote be stitched from two cells and still pass.

Case and diacritics are compared exactly.

**Outcomes:**
- **Pass:** an exact match after normalisation, at least 4 words, starting and ending where a sentence, a paragraph, a heading line, a table cell or a list item starts and ends. The first sentence under a heading and the last one before a blank line therefore qualify.
- **Partial**, reported and never counted as a pass: the match needs a word hyphenated at a line end re-joined (try both readings: the word split in two, or a real compound such as `peut-être`); it differs only by accents; it crosses table cells; it is shorter than 4 words; it crosses a paragraph break; or it starts or ends mid-sentence.
- **Fail:** anything else. A single changed or added word is a Fail, because one word can flip a meaning; so is a difference of case. A Fail row has no hit.

A quote that exists is not proof that it is faithful in context. The boundary rule catches a quote cut before its qualifier; judgement in check 5 catches the rest, and stays Inference.

## Known limits, always stated

- Duplicate detection runs within a group. A duplicate stated in two groups is missed unless the entries share a member.
- A source that is not Markdown or plain text was not read.
- The result holds for the documents as they were at the stated date.
