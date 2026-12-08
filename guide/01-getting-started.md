# Getting started

Set up VS Code and your analysis folder, bring in the sources, and run your first analysis with the `cobol-analyst` agent.

See also: [Guide index](README.md) | [The agent](02-agent.md) | [Prompts](03-prompts.md) | [Troubleshooting](07-troubleshooting.md)

## 1. Prerequisites

- VS Code 1.108.2 or later, with GitHub Copilot Chat 0.36.2 or later and agent mode available.
- Zowe Explorer, configured for your mainframe access. Version 3.5.0 or later is needed for **Download All Members...**.
- The existing document converter, for business documents only (Word, PDF, and similar into Markdown). Source code is never converted.
- A clone of this repository (`agents-prompts`).
- A local analysis folder, one per project or application area.

## 2. Workspace setup

The agent, the prompts, and the instructions live in `agents-prompts/simple-agents/.github/`. VS Code finds them only when the `simple-agents/` folder (the one that contains `.github/`) sits at the root of a workspace folder.

**Option A (recommended): multi-root workspace**

1. Open your analysis folder in VS Code (**File > Open Folder...**).
2. Run **File > Add Folder to Workspace...** and add the `agents-prompts/simple-agents` folder (not the repo root — Copilot needs `simple-agents/.github/` at a workspace-folder root).
3. Save the workspace (**File > Save Workspace As...**) so you can reopen both folders together.
4. Trust the workspace when VS Code asks (**Manage Workspace Trust**). Several chat settings are ignored in an untrusted workspace.

`git pull` in `agents-prompts` keeps the files current; nothing needs to be copied.

**One rule set per window.** Add exactly one of `simple-agents/` or `copilot-skills-lab/` as a workspace folder per VS Code window; both together load two conflicting rule sets. The skills lab is opt-in and experimental: see [copilot-skills-lab/README.md](../copilot-skills-lab/README.md) to open it and [ADDING-A-SKILL.md](../copilot-skills-lab/ADDING-A-SKILL.md) to extend it.

**Option B (fallback): copy `simple-agents/.github/`**

Use this if the multi-root setup does not load the instructions (see [Troubleshooting](07-troubleshooting.md#instructions-are-not-applied)).

1. Copy the `simple-agents/.github/` folder of `agents-prompts` to the root of your analysis folder.
2. Open only the analysis folder and trust it.
3. Copy again after every `git pull`; copies do not update themselves.

## 3. Folder layout

Keep this layout at the root of your analysis folder. Use lowercase folder names.

```text
<analysis folder>/
  documents/   business documents converted to Markdown (specifications, test plans, change requests)
  programs/    raw source from Zowe: COBOL, copybooks, JCL/PROC, DDL, ... (.cbl, .cpy, .jcl, or no extension)
  analysis/    outputs written by the agent (do not create files here yourself)
```

- **Source stays raw.** Do not convert `.cbl`, `.cpy`, `.jcl` or extensionless members to Markdown. Raw source is authoritative and lets the agent cite source lines.
- **Only documents are converted.** The agent reads Markdown and plain text. Other formats (for example `.docx`, `.pdf`) are listed as `Unknown (not analyzed)` with a request to convert them.
- **Outputs go to `analysis/`.** `/project-analysis` writes its set directly into `analysis/`; the other prompts use `analysis/<slug>/` unless you give a path. Details are in [Reading the outputs](05-reading-the-outputs.md).
- The agent never writes into `.github/` folders and never edits sources or documents during analysis.

## 4. Getting sources with Zowe Explorer

The agent has no mainframe access. You retrieve the members it needs. Start with the entry artifacts (the program, job, or copybook named in the change) and add more when the agent asks for them under `Required next:`. Do not use the Zowe CLI.

### Way 1 (recommended): download into `programs/`

Zowe Explorer 3.5.0 or later:

1. In the Zowe Explorer **Data Sets** view, expand your profile and find the source data set (for example `HLQ.SRC.COBOL`).
2. Right-click the data set and choose **Download All Members...**.
3. Untick **Generate Directory Structure**.
4. Set **Override File Extension** to match the content, for example `cbl` for COBOL, `cpy` for copybooks, `jcl` for JCL.
5. Pick the `programs/` folder of your analysis folder as the target.
6. Repeat for each data set you need (COBOL, copybook, JCL/PROC, DDL libraries).

Before Zowe Explorer 3.5.0: open each member and use **File > Save As** into `programs/`.

### Way 2: Add to Workspace (virtual folder)

Zowe Explorer 3.1.0 or later:

1. Right-click the data set in Zowe Explorer and choose **Add to Workspace**.
2. The data set appears as a workspace folder (URI scheme `zowe-ds`); members may have no extension.

Limitation: the agent can list and read members there, but search in such a folder may return nothing or partial results, so it marks search coverage as `Unknown` and asks you to download locally. Use Way 1 for any serious analysis.

### Record provenance

The agent cannot see Zowe. For each retrieval, note the data set, the member, the retrieval date, and the version marker if you know it. State them in your request (or in a short note file next to the sources); the agent puts them in its provenance table. With **Download All Members...** the data set name is not kept in the file path unless you name the folder after it.

## 5. Selecting the agent and the model

1. Open the Chat view and switch to agent mode.
2. In the agents dropdown, select `cobol-analyst`.
3. In the model picker, choose your model (for example Claude Sonnet 5). The files do not set a model.
4. Check the tools: **Configure Tools** should show `read`, `search`, `edit`, and `todo` enabled.

The five prompts (`/project-analysis`, `/log-anomaly`, `/analyze-change`, `/document-program`, `/revalidate-analysis`) select `cobol-analyst` by themselves. See [Prompts](03-prompts.md).

## 6. Verify the setup

1. The agents dropdown lists `cobol-analyst`.
2. Typing `/` in chat lists `analyze-change`, `document-program`, `log-anomaly`, `project-analysis`, and `revalidate-analysis`.
3. After you send a message, the **References** list of the answer includes `copilot-instructions.md`. In a multi-root workspace it may be missing; the agent is instructed to read it itself, and you can attach it manually (**Add Context** > `copilot-instructions.md`).

If a check fails, see [Troubleshooting](07-troubleshooting.md).

## 7. First run in 5 steps

1. **Prepare.** Put the converted change request or specification in `documents/` and download the entry program, its copybooks, and its job into `programs/`.
2. **Run.** In chat, type `/project-analysis` followed by a short description, for example (synthetic sample names):

   ```text
   /project-analysis CR-SYN-001 extend customer status code from 1 to 2 characters; sources from SYN.CUST.COBOL and SYN.CUST.COPY, retrieved 2026-10-06
   ```

   For a quick single change or one program, use `/analyze-change` or `/document-program` instead (see [Prompts](03-prompts.md)).
3. **Read the answer.** The first line gives the output folder. Claims carry a label: Confirmed (evidenced in the source, JCL, copybook, or DDL itself, with a citation), Inference, or Unknown, often with a 0-100 confidence score. `To be confirmed` accompanies Unknown values.
4. **Handle `Required next:`.** Retrieve the `Blocking` items through Zowe into `programs/`. Answer open questions in `analysis/06_open_questions.md` (`Answer:` field).
5. **Re-run.** Run `/project-analysis` again with no text. The agent updates the set in place and appends a version-history entry. Repeat until no Blocking items remain.

Expected behavior: the steps above follow the current `.github` files; they have not yet been verified in a real corporate Copilot run (test T-023 pending).

Next: the full project lifecycle in [Project workflow](04-project-workflow.md).
