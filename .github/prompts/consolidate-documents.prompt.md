---
name: consolidate-documents
description: Organise a folder of application documents (CTD, CFD, descriptions, procedures) into a consolidated, source-traceable set and check it, before any code analysis.
argument-hint: Documents folder [app: <APP>] [Document language: fr] [Document use: guide|check|none] [Document roles: file = role; ...] [lang: en|fr]
agent: orchestrator
tools: ['read', 'search', 'edit', 'todo', 'runSubagent']
---

Organise the documents named by the user with the [knowledge-consolidation](../skills/knowledge-consolidation/SKILL.md) skill, then write the results.

Writes files: yes (through `.github/skills/documentation-generation/SKILL.md` only)

## Input

- Subject is the documents folder after `/consolidate-documents`. If empty, ask one question: which folder holds the documents. Never search for it.
- `app: <APP>` names the application and the output root `retro/<APP>/`. If absent, ask one question.
- `Document language:` is what the documents are written in (often `fr`); `Document use:` is `guide` (default for a named folder), `check` or `none`; `lang: en|fr` or `Task language:` is what the AI writes. Restate all three in the first line of the answer.
- `Document roles:` is the user's own statement of which document is what (a CTD, part 2 of another, a copy or a later version, the development it describes). Use it first; it is not a guess.
- A prompt's `tools:` list sets the tools it can use, so `runSubagent` is listed; if it is unavailable the batches are halved and run one at a time.
- This prompt only reads the documents folder. It never moves, renames or edits a source document.

## Pipeline (declared)

Read `retro/<APP>/progress.md` first. No such file: start at step 1. Otherwise continue at the phase it records, and stop with a message if it is waiting for a checkpoint that has no answers yet.

1. **Intake (A0 and A1).** Run `.github/skills/knowledge-consolidation/SKILL.md` in intake: type, relations, groups and status for every document. Then run `.github/skills/documentation-generation/SKILL.md` to write `index.md`, `00-scope.md`, `documents-index.md`, `required-next.md` and `progress.md`. **Stop at checkpoint 1.** The user confirms relations and groups, selects or excludes documents, and answers every `Q-nn` (an older CTD stays unused until answered).
2. **Consolidation (A2).** After checkpoint 1: apply the answers (the writer's retro branch), then run `knowledge-consolidation` on one group and have the writer write `consolidated/<group>.md`, `conflicts.md` and `documents-map.md` as needed. One group per run; repeat the prompt for the next.
3. **Check (A3).** When a group is consolidated, run `knowledge-consolidation` in check on it and have the writer write `consolidation-check.md`. After the last group, **stop at checkpoint 2**: the user reviews the check and confirms the set.
4. `Document use: none`: write nothing, say so, stop. `check`: do step 1 only.
5. Do not run other skills; name them under `Suggested next:`.

## Final answer

Start with the output root path. Then, in this order:

1. **Fields:** Task language, Document language, Document use.
2. **Phase:** the phase run, and what the next run will do.
3. **Files written:** created or updated files.
4. **Documents:** counts by status; groups; conflicts.
5. **Waiting for:** the checkpoint and the questions it needs, or `Nothing`.
6. **`Required next:`** per `shared/templates/required-next-format.md`, Blocking first.

Entries and check rows stay in the files.
