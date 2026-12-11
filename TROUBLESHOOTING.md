# Troubleshooting

Symptoms you may meet when using the `orchestrator` agent, the nine prompts and the eight skills, with what to check. Setup is in [README.md](README.md); how to read an answer is in [READING-OUTPUTS.md](READING-OUTPUTS.md).

## `orchestrator` is not in the picker

- The folder that holds `.github/agents/orchestrator.agent.md` must be a **workspace-folder root**. Open `agents-prompts/` itself with **File > Open Folder**, or add it with **File > Add Folder to Workspace...**; a parent folder does not work, because Copilot needs `.github/` directly inside a workspace-folder root. With the copy fallback, `.github/` must sit directly in the root of the analysis folder, together with `shared/`.
- Trust the workspace (**Manage Workspace Trust**).
- Put chat in **Agent mode**, then reload the window (**Developer: Reload Window**).
- Check that no other agent in your profile or workspace is also called `orchestrator`.

## A prompt is not found

Typing `/` does not list `analyze-program`, `impact-analysis`, `plan-tests`, `generate-documentation`, `generate-ctd`, `consolidate-documents`, `retro-start`, `retro-continue` or `retro-status`.

- Same checks as above: the prompts live in `.github/prompts/` of a workspace-folder root.
- File names must end in `.prompt.md`; do not rename them.
- You can also run a prompt with **Chat: Run Prompt** from the Command Palette.
- If a prompt runs with the wrong agent, select `orchestrator` manually and run it again.

## Instructions are not applied

Answers ignore the rules (no Confirmed / Inference / Unknown labels, no `Required next:`, invented names), or the **References** list of the answer does not show `copilot-instructions.md`.

- Open **References** under the answer and look for `.github/copilot-instructions.md`.
- In a **multi-root workspace** it may not be attached automatically (Inference, 70). The orchestrator is instructed to read it itself; you can also attach it with **Add Context** > `copilot-instructions.md`, or switch to the copy fallback described in [README.md](README.md#3-open-it-in-vs-code).
- Check that `github.copilot.chat.codeGeneration.useInstructionFiles` is enabled (default). Corporate policy may lock it.
- If your analysis folder has its own `.github/copilot-instructions.md`, two global instruction files load in the same window. Remove or rename one.
- A domain checklist (DB2, CICS, MQ, VSAM) was not used: the skills read them **by content marker**, so a program without `EXEC SQL` legitimately never loads the DB2 checklist. If the marker is there and the checklist was skipped, say "read `shared/checklists/db2.md`" and re-ask.

## Skills are not listed

The answer never shows a `<skills>` block and no `SKILL.md` appears in References.

- `chat.useAgentSkills` is experimental, default off, ignored in an untrusted workspace, and needs Agent mode with the `readFile` tool. Inference (70): the organisation's "Editor preview features" policy must also allow it. See [docs/research.md](docs/research.md).
- This is **not** a failure: with the flag off, the orchestrator's router table names the same `SKILL.md` paths and the agent reads them with `readFile` (the router fallback). References then shows the file read by `readFile` instead of a `<skills>` entry.
- A skill missing from the router table is invisible when the flag is off. The table must have exactly one row per folder in `.github/skills/`.

## The wrong skill answers

- Each skill's description states "Use when ..." and "Do not use for ... (use `<skill>`)", and the eight are written to be disjoint. Check the trigger wording against the table in [ADDING-A-SKILL.md](ADDING-A-SKILL.md#trigger-disjointness-table).
- Common cases by design: "who uses X" and "what does this change break" belong to `impact-analysis`, not to the content skills; writing files belongs only to `documentation-generation`.
- `test-planning` instead of `impact-analysis`, or the reverse: the question decides. "What does this change affect / who uses X" is `impact-analysis`, which owns the live reverse lookups (a hop-by-hop graph or a map of many members is `trace-dependencies`). "Which tests do I run, and how do I prepare their data" is `test-planning`, which consumes the dependencies the impact analysis established and never re-derives them. If the test plan reports its dependencies as `Unknown (not analyzed)`, run `/impact-analysis` first, then `/plan-tests`.
- Workaround for one request: name the skill or run the matching prompt. Fix for good: narrow the overlapping descriptions and update both neighbours' "Do not use for" clauses.

## `edit` is blocked or nothing was written

- **Configure Tools** must show `read`, `search`, `edit` and `todo` for `orchestrator`. Your organization may restrict tools; enable them if allowed, otherwise report it to your administrator.
- If `edit` is blocked, no file can be written. Ask for the output in chat and save it into the analysis folder yourself.
- If `edit` works but nothing was written, the **write guard** held: only `documentation-generation` writes, and only when the prompt declares `Writes files: yes` or you explicitly ask to write, save, update or revalidate files. `/analyze-program` never writes. Run `/generate-documentation` instead.

## Zowe data-set folder: search is incomplete

You used Zowe Explorer **Add to Workspace** (a `zowe-ds` folder) and members are missed, search coverage is reported `Unknown`, or you are asked to download locally.

- Expected: in a `zowe-ds` folder members can be listed and read, but text and file search may return nothing or partial results. No search hit there never means "not used", which is why coverage is stated as `Unknown`.
- Fix: download the members into a local `programs/` folder with **Download All Members...** (Zowe Explorer 3.5.0 or later; untick **Generate Directory Structure**; set **Override File Extension** such as `cbl`, `cpy`, `jcl`). Before 3.5.0, open each member and use **File > Save As**. Then re-run.
- A folder display name such as `[SDEV]HLQ.SRC.COBOL` is not evidence of a dataset name until you confirm it.

## Documents are listed as "not analyzed"

- Only Markdown and plain text are read. Convert Word, PDF, Excel and similar documents with the document-to-Markdown converter and put the result in `documents/`. Anything else is reported `Unknown (not analyzed)` with a conversion request in `Required next:`.
- Do **not** convert source code. Raw `.cbl`, `.cpy`, `.jcl` and extensionless members are read directly.
- If a requirement ID or a table was lost in conversion, only what is visible in the Markdown is cited. Fix the converted file and re-run.

## Labels look wrong

- `Confirmed` means directly evidenced in raw source read during that run, with a citation. A statement supported only by a document, a code comment, your request or an earlier analysis is `Inference` at most. This is by design, not an error.
- Few or no `Confirmed` items usually means sources are missing: check `Required next:` and retrieve the Blocking items.
- `Original not checked - To be confirmed` means a Markdown copy of source was read because no raw member exists. Download the raw member.
- A `Confirmed` item with no citation, or a citation you cannot find in the file, is a defect: ask for the evidence or a relabel, re-run `/generate-documentation` on the `analysis-index.md`, and report it.

## Output in the wrong folder

The first line of a writing answer names the output root, chosen in this order: a path you gave, then a matching existing `analysis-index.md`, then `analysis/<slug>/` at the root of the workspace folder holding the sources or `documents/`.

- Give an explicit path in the request to force the location; that always wins.
- In a multi-root workspace, keep `documents/` and `programs/` in the analysis folder, not in this repository, so outputs land next to them.
- If several analysis sets match, the candidates are listed and you are asked; answer with the path.
- Nothing is written into `.github/`, `shared/`, `documents/` or source folders, and sources are never edited. If it happened, stop and report it.

## Uppercase data-set folder names

- Member file names downloaded from Zowe are usually uppercase (for example `ZZBILL01.cbl`); that is fine, and artifact type is decided from **content markers**, never from the name, folder or extension.
- Keep the folder names themselves lowercase (`documents/`, `programs/`, `analysis/`) so output locations and paths stay predictable.

## It asks instead of working

- An empty prompt (for example `/analyze-program` with no text), a subject naming more than one artifact, or an ambiguous request gets exactly one question. Answer it.
- One skill runs per request and skills never chain automatically: a `Suggested next:` line is a suggestion, so run it yourself if you want it.

## A JCL rule was stored, or keeps being proposed

The store is `.github/skills/jcl-analysis/references/jcl-local-rules.md`.

- **An entry appeared that you did not confirm.** Only `Confirm rule <ID>` may store one. Delete
  the entry, and check `git diff` on that file: nothing else should have changed. Report it, the
  phrase is the whole gate.
- **The same candidate is proposed every run.** It was never stored. Either confirm it, or reply
  `Reject rule <ID>` so it is recorded as rejected and dropped.
- **A rule you stored is ignored.** Check `Status:` is exactly `Validated`, that the entry sits
  under the right category heading, and that its `Review-by` date has not passed: past it the
  entry is `Stale` and is not applied. Run static check 9 for missing mandatory fields.
- **A rule is reported as `Confirmed`.** That is wrong: a stored rule is `Inference` at most,
  cited by ID. Confirmed means read in the analysed source this run.
- **Two entries contradict each other.** Expected behaviour is to report both IDs and stop.
  Resolve it by superseding one: a new entry whose `Supersedes` names the old ID.

## How to report an issue

Collect the following, mask any production or personal data, and report it to the maintainers of this repository:

- VS Code, Copilot Chat and Zowe Explorer versions, the model used, and whether `chat.useAgentSkills` was on.
- Setup: multi-root or copy fallback; local `programs/` or a `zowe-ds` folder.
- The exact prompt or question you typed.
- The relevant part of the answer and its **References** list.
- What you expected, and which rule in `.github/` or `shared/` you think was not followed.

Do not edit the rules in `.github/` or `shared/` to work around a problem; report the rule change that is needed. Changing a skill or adding one follows [ADDING-A-SKILL.md](ADDING-A-SKILL.md).
