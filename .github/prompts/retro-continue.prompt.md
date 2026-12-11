---
name: retro-continue
description: Continue the retro documentation of an application from where progress.md says it stopped: the next batches of the current phase.
argument-hint: app: <APP> [phase=<B1-B7>] [batches=<k>] [lang: en|fr]
agent: orchestrator
tools: ['read', 'search', 'edit', 'todo', 'runSubagent']
---

Run the next batches of the retro set of the application named by the user, with the skills of the current phase, then write the results.

Writes files: yes (through `.github/skills/documentation-generation/SKILL.md` only)

## Input

- `app: <APP>`: the retro set under `retro/<APP>/`. If absent or not found, ask one question.
- `phase=<B1-B7>` forces a phase; otherwise use the `Phase:` and `Next action:` of `progress.md`. `batches=<k>` is the number of batches to run (default 3). Restate the task language, from the recorded `Language:`, in the first line.
- State lives in files only: this prompt never relies on the chat history, so it can be run in a new chat.

## Pipeline (declared)

Read `retro/<APP>/progress.md`, `index.md` and `00-scope.md` first. Stop with a message when a checkpoint has no answer yet, or when Part A is required and not done.

1. **B2 Extraction.** Run `.github/skills/trace-dependencies/SKILL.md` in batch mode on the next `Planned` batches (a subagent per batch where available; otherwise halve the batch). The writer writes `edges/B<nnn>.md` and updates the inventory rows to `Extracted`. A batch with no log entry is redone and overwritten. Stop after the first batch of the set for review.
2. **B3 Reverse.** Run trace-dependencies to invert the stored rows into `reverse/`. Do not search the workspace.
3. **B4 Cards.** The writer renders 20 to 25 `members/<TYPE>/<MEMBER>.md` cards per run from the stored rows; no source is re-read. With `Document use: guide`, add each card's `Document says` line from `documents-map.md`.
4. **B5 Cross-cutting.** Run trace-dependencies for flows, `datasets.md`, `callgraph/` and the job-to-job links, about 10 jobs per run. **Stop for the user to approve the subsystem grouping.**
5. **B6 Conflicts.** Run `.github/skills/knowledge-consolidation/SKILL.md` in compare, then write `conflicts.md`. Skip when `Document use` is `none`.
6. **B7 Validation.** Run trace-dependencies for the gates and the sampling of `graph-assembly.md`, then write `coverage.md`, `required-next.md` and the index. **Stop for the final review.**
7. Apply answered questions first, through the writer's retro branch. Do not run other skills; name them under `Suggested next:`.

## Final answer

Start with the output root path. Then, in this order:

1. **Phase:** the phase and batches run, and what is left.
2. **Files written:** created or updated files.
3. **Counts:** inventory by status, edges by status, open conflicts.
4. **Waiting for:** the checkpoint and what it needs, or `Nothing`.
5. **Next action:** one line a new chat can follow.
6. **`Required next:`** per `shared/templates/required-next-format.md`, Blocking first.
