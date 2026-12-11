---
name: retro-status
description: Report where the retro documentation of an application stands: phase, counts, open questions. Reads files and writes none.
argument-hint: app: <APP>
agent: orchestrator
tools: ['read', 'search']
---

Report the state of the retro set of the application named by the user.

Writes files: no

## Input

- `app: <APP>`: the retro set under `retro/<APP>/`. If absent or not found, ask one question and stop.

## Procedure

1. Read `retro/<APP>/progress.md`, `index.md`, `00-scope.md` and `required-next.md`. Read `inventory.md` and `documents-index.md` only for counts.
2. Answer in chat, in this order:
   - **Fields:** Task language, Document language, Document use, from the recorded values.
   - **Phase:** the phase, what it waits for (a checkpoint or nothing), and the `Next action:` line.
   - **Counts:** documents by status; inventory by status (`Pending`, `Extracted`, `Carded`, `Failed`); edges by status; open conflicts.
   - **Blocking items:** in full, with their `Q-nn`; the Non-blocking items as a count.
3. Report only what the files say. If a count cannot be read, write `Unknown - To be confirmed`; never estimate. Do not extract, edit or write anything, and do not run a skill.
4. Last line: `Suggested next:` the prompt that moves the work, for example `/retro-continue app: <APP>`.
