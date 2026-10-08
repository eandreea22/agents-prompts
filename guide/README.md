# User guides

These guides show mainframe developers how to use the `cobol-analyst` agent and its prompts in VS Code with GitHub Copilot Chat and Zowe Explorer.
See also: [repository README](../README.md), [global rules](../simple-agents/.github/copilot-instructions.md).

## The toolkit in one paragraph

This repository holds GitHub Copilot customization files: one custom agent (`cobol-analyst`), five prompts (`/project-analysis`, `/log-anomaly`, `/analyze-change`, `/document-program`, `/revalidate-analysis`), global rules (`copilot-instructions.md`), and domain checklists for COBOL, JCL, DB2, VSAM, CICS, and MQ. You keep the mainframe source raw (`.cbl`, `.cpy`, `.jcl`, or members without an extension) in a local `programs/` folder, downloaded with Zowe Explorer (or added with Zowe **Add to Workspace**). Only business documents are converted to Markdown, into `documents/`. The agent reads these files and writes evidence-based Markdown outputs into `analysis/`. Every statement carries a label (`Confirmed`, `Inference`, or `Unknown`, with an optional 0-100 confidence score), and every gap ends up in a `Required next:` list for you to retrieve or answer. The agent has no mainframe access and never edits your sources; its tools are `read`, `search`, `edit` (outputs only), and `todo`.

## Guides

| Guide | Covers | Read when |
|---|---|---|
| [01-getting-started.md](01-getting-started.md) | Prerequisites, workspace setup, folder layout (`documents/`, `programs/`, `analysis/`), getting sources with Zowe, selecting the agent and model, first run in 5 steps | You start, or set up a new analysis folder |
| [02-agent.md](02-agent.md) | What `cobol-analyst` does and does not do, its tools, response modes, how it picks checklists, global rules summary | You want to know how the agent behaves |
| [03-prompts.md](03-prompts.md) | Each of the five prompts (purpose, input, what it reads and writes, examples, re-run behavior) and a "which prompt do I use?" table | You are about to run a prompt |
| [04-project-workflow.md](04-project-workflow.md) | End-to-end project life: documents, `/project-analysis`, answering open questions, development, testing with `/log-anomaly`, closing; worked synthetic example | You run a whole project with the toolkit |
| [05-reading-the-outputs.md](05-reading-the-outputs.md) | Each output file, labels and confidence, `Required next:` (Blocking / Non-blocking), `REQ-`/`Q-`/`TSK-`/`ANO-` IDs, answering questions, reviewing code snippets safely | You open the files in `analysis/` |
| [06-customization.md](06-customization.md) | Project-specific instructions file, adjusting `applyTo` patterns, adding checklists, reporting needed rule changes | You adapt the toolkit to your application |
| [07-troubleshooting.md](07-troubleshooting.md) | Agent or prompt missing, instructions not applied, incomplete Zowe search, wrong labels, wrong output folder, how to report issues | Something does not work as described |
| [08-maintenance.md](08-maintenance.md) | Playbooks for adding, modifying, and deleting instructions, prompts, and the agent; validating changes; reverting; common pitfalls | You maintain the `simple-agents/.github/` toolkit itself |

## Reading order

1. New users: 01, then 03, then 05. Run a first `/document-program` or `/analyze-change` on a small member before a full project.
2. Project leads and developers on a change project: add 04, then keep 05 open while reviewing the outputs.
3. Before adapting anything to your application: 02 and 06.
4. When something fails: 07 first, then the repository README troubleshooting table.
5. When you maintain the toolkit (add / modify / delete files in `simple-agents/.github/`): 08, with 02 and 06 as background.

## Status of these guides

The guides describe the behavior defined in the `simple-agents/.github/` files of this repository. Behavior marked "expected behavior" has not yet been verified in a real corporate Copilot run (test T-023 pending). If what you see differs, follow [07-troubleshooting.md](07-troubleshooting.md) and report it.

The `simple-agents/.github/` files are the source of truth. These guides live outside `simple-agents/.github/` so that Copilot does not load them as instructions.
