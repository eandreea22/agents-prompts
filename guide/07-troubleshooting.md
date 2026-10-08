# Troubleshooting

Symptoms you may meet when using `cobol-analyst` and its prompts, with what to check. Items not yet verified in a real corporate Copilot run (test T-023 pending) are marked as expected behavior.

See also: [Guide index](README.md) | [Getting started](01-getting-started.md) | [Reading the outputs](05-reading-the-outputs.md) | [Customization](06-customization.md)

## The agent is not in the picker

`cobol-analyst` is missing from the agents dropdown.

- The folder that contains `.github/agents/cobol-analyst.agent.md` must be a **workspace-folder root**. Add `agents-prompts/simple-agents` with **File > Add Folder to Workspace...** (not the repo root — Copilot needs `.github/` directly inside a workspace-folder root). With the copy fallback, `.github/` must sit directly in the root of the analysis folder.
- Trust the workspace (**Manage Workspace Trust**).
- Make sure chat is in agent mode, then reload the window (**Developer: Reload Window**).
- Check that no other agent in your profile or workspace uses the name `cobol-analyst`.

## A prompt is not found

Typing `/` does not list `project-analysis`, `log-anomaly`, `analyze-change`, `document-program`, or `revalidate-analysis`.

- Same checks as above: the prompts live in `simple-agents/.github/prompts/` of a workspace-folder root.
- File names must end in `.prompt.md`; do not rename them.
- You can also run a prompt with **Chat: Run Prompt** from the Command Palette.
- If the prompt runs with the wrong agent, select `cobol-analyst` manually and run it again.

## Instructions are not applied

Answers ignore the rules (no Confirmed/Inference/Unknown labels, no `Required next:`, invented names), or the **References** list of an answer does not show `copilot-instructions.md`.

- Open **References** under the answer and look for `copilot-instructions.md`.
- In a **multi-root workspace** it may not be attached automatically. The agent is instructed to read it itself; you can also attach it (**Add Context** > `copilot-instructions.md`), or switch to the copy fallback in [Getting started](01-getting-started.md#2-workspace-setup).
- Check that the setting `github.copilot.chat.codeGeneration.useInstructionFiles` is enabled (default). Corporate policy may lock it.
- A domain checklist (COBOL, JCL, DB2, VSAM, CICS, MQ) is not used: ask the agent to read it, for example "read the DB2 checklist", then adjust its `applyTo` pattern (see [Customization](06-customization.md)).

## A tool is disabled or `edit` is blocked

- **Configure Tools** must show `read`, `search`, `edit`, and `todo` for `cobol-analyst`. Your organization may restrict tools; enable them if allowed, otherwise report it to your administrator.
- If `edit` is blocked, the agent cannot write files. Ask it to return the outputs in chat and save them yourself in the analysis folder.

## Zowe virtual folder: search is incomplete

You used Zowe Explorer **Add to Workspace** (a `zowe-ds` folder) and the agent misses members, says search coverage is `Unknown`, or asks you to download locally.

- Expected behavior: in a `zowe-ds` folder the agent can list and read members, but text and file search may return nothing or partial results. Instruction `applyTo` patterns also may not work there.
- Fix: download the members into a local `programs/` folder with **Download All Members...** (Zowe Explorer 3.5.0 or later; untick **Generate Directory Structure**; set **Override File Extension**), or **File > Save As** before 3.5.0. Then run the prompt again.

## Documents are listed as "not analyzed"

The answer lists a document as `Unknown (not analyzed)`.

- The agent reads only Markdown and plain text. Convert Word, PDF, and similar documents with the existing converter and put the result in `documents/`.
- Do not convert source code. Raw `.cbl`, `.cpy`, `.jcl` or extensionless members are read directly.
- If a requirement ID or a table was lost in conversion, the agent cites only what is visible in the Markdown; fix the converted file and re-run.

## Confirmed labels look wrong or are missing

- **Confirmed** means directly evidenced in the code, JCL/PROC, copybook, or DDL/resource definition the agent read, with a citation. A statement supported only by documents, code comments, your request, or an earlier analysis is Inference at most. This is by design, not an error.
- Few or no Confirmed items usually means sources are missing. Check `Required next:` and retrieve the `Blocking` items.
- `Original not checked - To be confirmed` means the agent read a Markdown copy of a source because no raw file exists. Download the raw member.
- A Confirmed item without a citation, or a citation you cannot find in the file, is a defect: ask the agent to show the evidence or relabel it, and run `/revalidate-analysis` on the set. Report it (see below).

## Outputs are in the wrong folder

The first line of every answer names the output root. The agent picks it in this order:

1. A path you give in the request (this always wins; use it to fix the location).
2. An existing analysis with a matching `analysis-index.md` (it updates that set).
3. Otherwise `analysis/<slug>/` at the root of the workspace folder that holds the sources; for `/project-analysis`, `analysis/` at the root of the folder that holds `documents/`, files directly in it.

- In a multi-root workspace, keep `documents/` and `programs/` in the analysis folder, not in `agents-prompts`, so outputs land next to them.
- If several analysis sets match, the agent lists them and asks; answer with the path.
- The agent never writes into `.github/` folders and never edits sources. If it did, stop and report it.

## Uppercase folder names

- `/project-analysis` looks for a `documents/` folder in any letter case, so `DOCUMENTS/` is found.
- For the rest, use the lowercase names `documents/`, `programs/`, and `analysis/` as in [Getting started](01-getting-started.md#3-folder-layout). Mixed names make output locations and paths harder to follow.
- Member file names from Zowe are usually uppercase (for example `MEMBER.cbl`); that is fine. `applyTo` matching is case-insensitive.

## The agent asks instead of working

- An empty prompt (for example `/analyze-change` with no text) gets one question; answer it. Exception: `/project-analysis` with no text updates an existing project set.
- `/log-anomaly` needs a project set: run `/project-analysis` first.

## How to report an issue

Collect the following, mask any production or personal data, and report it to the maintainers of `agents-prompts`:

- VS Code, Copilot Chat, and Zowe Explorer versions, and the model used.
- Setup: multi-root or copy fallback; local `programs/` or `zowe-ds` folder.
- The exact prompt or question you typed.
- The relevant part of the answer, and the **References** list.
- What you expected and which `.github` rule you think was not followed.

Apart from the `applyTo` adjustments described in [Customization](06-customization.md), do not change the rules in the `.github` files to work around a problem; report the needed rule change instead.
