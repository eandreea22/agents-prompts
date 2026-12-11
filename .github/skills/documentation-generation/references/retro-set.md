# documentation-generation - reference: retro set

Applies when the request is `/consolidate-documents`, `/retro-start` or `/retro-continue`, or the index is `index.md` with `Set type: retro`. Document file shapes: `shared/templates/consolidation-rows.md`; code file shapes: `shared/templates/retro-code-rows.md`. The evidence comes from `knowledge-consolidation` and `trace-dependencies` in this conversation; the writer produces no new findings.

## Output root

1. A path the user gives.
2. An existing `retro/<APP>/index.md` for this application.
3. Otherwise `retro/<APP>/` at the root of the workspace folder that holds the sources. `<APP>` is the application name the user states, in lowercase kebab-case. Not stated: ask one question.

**The declared documents folder is a source folder.** Never write into it, whatever it is called. Source documents are never moved, renamed or edited.

## Files, by phase

Paths relative to the output root. Create a file only when its phase produced content; never an empty file.

| Phase | Files |
|---|---|
| Intake (A1) | `index.md`, `00-scope.md`, `documents-index.md`, `required-next.md`, `progress.md` |
| Consolidation (A2) | `consolidated/<group>.md` per group, `conflicts.md` when a disagreement exists, `documents-map.md` when an entry names a member |
| Check (A3) | `consolidation-check.md`; update `progress.md` |
| B1 Inventory | `inventory.md` (split by type above about 250 rows), `coverage.md` |
| B2 Extraction | `edges/B<nnn>.md` for each batch; the inventory rows updated to `Extracted` |
| B3 Reverse | `reverse/<shard>.md` |
| B4 Cards | `members/<TYPE>/<MEMBER>.md`, the inventory rows updated to `Carded` |
| B5 Cross-cutting | `flows/<JOB>.md`, `flows/_network-<subsystem>.md`, `datasets.md`, `callgraph/<subsystem>.md` |
| B6 Conflicts | `conflicts.md`: code rows added to the document rows |
| B7 Validation | `coverage.md`, `required-next.md`, `index.md` counts and version history |
| Any run | `resolved-questions.md` only when an item was resolved |

- `00-scope.md`: documents folder, `Document language`, `Document use`, `Task language`, the declared roles as the user gave them, and later the code libraries.
- `documents-map.md`: one row per entry that names a member: Document, Section, Member, Statement (`CE-nnn` and its quote), Label.
- `index.md`: `Set type: retro`, `Language:`, `Document language:`, `Document use:`, `Phase reached:`, a Files table (file, content, status), counts, the Blocking items in full, and Version history.
- `required-next.md`: the open register only, items per `shared/templates/required-next-format.md` with stable `Q-nn` IDs, each with an empty `Answer:` line. Never renumbered or reused.
- `progress.md`: `Phase:` (`A1`, `A2`, `A3`, `A done`), `Waiting for:` (`checkpoint 1`, `checkpoint 2` or nothing), a groups table (group, documents, consolidated, checked), a batch log (date, phase, group, files written), and `Next action:` in one line a new chat can follow.

## Phase and checkpoint rules

- Part B needs Part A at checkpoint 2, or `Document use: none` in `00-scope.md`. Otherwise say what is missing and stop.
- A1 ends at checkpoint 1 and A3 at checkpoint 2. A phase never starts before the previous checkpoint is answered; say what is waiting.
- A batch is idempotent: a group file with no batch-log entry is redone and overwritten, never appended to.
- Selecting, excluding and confirming are the user's decisions. Never mark a document `Selected` or an older CTD usable without an answer.

## Answers in a retro set (Step 1)

Read `required-next.md`. For each item whose `Answer:` is not empty:

- Change the matching row of `documents-index.md` or, in Part B, the answer to a question about a member (a library, a copy chosen as canonical, a type): `Needs confirmation` to `Selected` or `Excluded`, a corrected relation, a declared role. Record the basis as `Inference (<higher score>) - the user's answer to Q-nn`. Never `Confirmed`.
- Create no `REQ-nn` and touch no `01` to `06` file: a retro set has none.
- Set `Status: Answered`, move the item verbatim to `resolved-questions.md`, remove it from `required-next.md`, and log it in `progress.md` and in the index Version history.
- An empty `Answer:` stays Open and untouched. Never invent an answer.

## Rules

- IDs (`DOC-`, `CE-`, `CON-`, `Q-`) are never renumbered, reused or deleted. A new one takes the next free number.
- Append exactly one Version history entry per run.
- Quotes stay in the original language and are never altered when rendered.
- The consolidated set is generated: it supports nothing until the user confirms it at checkpoint 2.
