---
name: retro-start
description: Start the retro documentation of an existing mainframe application: scope, then the inventory of every member, stopping for review.
argument-hint: app: <APP> libraries: <folders> [documents: <folder>] [Document use: guide|check|none] [Document language: fr] [lang: en|fr]
agent: orchestrator
tools: ['read', 'search', 'edit', 'todo', 'runSubagent']
---

Start the retro set of the application named by the user with the [trace-dependencies](../skills/trace-dependencies/SKILL.md) skill, then write the results.

Writes files: yes (through `.github/skills/documentation-generation/SKILL.md` only)

## Input

- `app: <APP>` names the application and the output root `retro/<APP>/`. If absent, ask one question.
- `libraries:` names the folders that hold the code: downloaded PDS folders, Zowe data-set folders (`[QUALIFIER]DATASET.NAME`), Markdown copies. If absent, ask one question. Never search the whole workspace for them.
- `documents:`, `Document use:` and `Document language:` follow `/consolidate-documents`. `Document use` is `guide` when a folder is named, `none` when none is.
- `lang: en|fr` or `Task language:` sets the task language; default English. Restate it, with the document fields, in the first line.
- This prompt never edits source files and never writes into a source folder or the documents folder.

## Pipeline (declared)

1. Read `retro/<APP>/progress.md` if it exists.
   - Part A is needed (`Document use: guide`) and `retro/<APP>/` has no document phase at checkpoint 2: stop and say to run `/consolidate-documents` first. Do not run it from here.
   - `Document use` is `none`, or `check`, or Part A is done: continue.
   - A code phase is already recorded: stop and say to use `/retro-continue`.
2. **Scope (A0).** Write `00-scope.md` (or extend it): the libraries with their kind and member counts, search coverage (`Unknown` for a `zowe-ds` folder), the application prefixes, the subsystems if the user states them, the symbolic environment (DEV or PROD) if stated, and the document fields. Write `index.md` with `Set type: retro` and `progress.md`.
3. **Inventory (B1).** Run `.github/skills/trace-dependencies/SKILL.md` for the inventory pass over every member of every library (a subagent per about 50 members where `runSubagent` is available). Then run `.github/skills/documentation-generation/SKILL.md` to write `inventory.md` and `coverage.md`, every row `Pending`. **Stop at the checkpoint:** the user reviews the counts and the members of unknown type.
4. Do not extract edges here, and do not run other skills; name them under `Suggested next:`.

## Final answer

Start with the output root path. Then, in this order:

1. **Fields:** Task language, Document language, Document use.
2. **Scope:** libraries, member counts, search coverage.
3. **Inventory:** counts by type and by status, duplicates found, members of unknown type.
4. **Files written:** created or updated files.
5. **Next action:** `/retro-continue` after the review, in one line.
6. **`Required next:`** per `shared/templates/required-next-format.md`, Blocking first.
