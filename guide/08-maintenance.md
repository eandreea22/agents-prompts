# Maintenance: adding, modifying, deleting toolkit files

Purpose: how to safely evolve the `simple-agents/.github/` toolkit — agent, prompts, instruction files — in this repository. Written for maintainers of `agents-prompts`. End users adapting the toolkit to their application should see [06-customization.md](06-customization.md); end users hitting errors should see [07-troubleshooting.md](07-troubleshooting.md).

See also: [Guide index](README.md) | [02-agent.md](02-agent.md) | [03-prompts.md](03-prompts.md) | [06-customization.md](06-customization.md) | [07-troubleshooting.md](07-troubleshooting.md)

> Status: all playbooks describe behavior as of Copilot Chat 0.36.2 and VS Code 1.108.2. If your environment differs, follow the Validating section and report divergences via the pattern in [07-troubleshooting.md](07-troubleshooting.md#how-to-report-an-issue).

## Before you start

One-minute checklist:

- You are working on a branch, not `main` directly.
- A multi-root workspace with a test analysis folder is open (see [01-getting-started.md](01-getting-started.md)).
- You have one or two small test members in `programs/` to exercise the change.
- You know which component you are changing: agent, prompt, instruction file, or global rules (`copilot-instructions.md`).

## Core principles

Four non-negotiables that apply to every change:

- **Preserve the evidence contract.** Never weaken `Confirmed` / `Inference` / `Unknown` semantics, the no-fabrication rules, or the `Required next:` format.
- **Keep rules canonical.** Each rule lives in one place. If a rule needs to appear twice, link to the canonical source instead of duplicating.
- **Keep the agent and prompts thin.** The agent carries the workflow; prompts frame tasks. New prompts delegate to the agent, they do not re-encode the workflow.
- **Validate before shipping.** Every change gets a quick test in Copilot Chat before commit. See Validating a change below.

## Scope map

Which file to edit depends on what you want to change:

| Change | Where | Impact |
|---|---|---|
| A new domain checklist (IMS, Natural, Easytrieve) | `simple-agents/.github/instructions/<name>.instructions.md` + agent marker row | Loaded when the marker appears in an artifact |
| A new prompt (`/compare-sources`, `/audit-security`) | `simple-agents/.github/prompts/<name>.prompt.md` | Available as a slash command |
| A new global rule (evidence, no-fabrication, style) | `simple-agents/.github/copilot-instructions.md` | Loaded on every request |
| Agent workflow (progressive gathering, response modes, change control) | `simple-agents/.github/agents/cobol-analyst.agent.md` | Loaded on every agent run |
| Output file shape (new field in a template) | `simple-agents/.github/instructions/analysis-output.instructions.md` or `project-output.instructions.md` | Affects every file the agent writes |
| Citation / traceability format | `simple-agents/.github/instructions/traceability.instructions.md` | Affects every citation |
| French translations | `simple-agents/.github/instructions/french.instructions.md` | Loaded on French requests only |

## Playbook: add a new instruction file

Typical example: a new domain checklist (IMS DL/I, Natural, Easytrieve, a DB2 federation layer).

1. **Create** `simple-agents/.github/instructions/<topic>.instructions.md`.
2. **Frontmatter** — `description` (one line, shown in the model's instruction list) and `applyTo` (narrow glob matching the file extensions and folder names for your domain). Never use `**` or `**/*` for a checklist; follow the `applyTo` rules in [06-customization.md](06-customization.md#adjusting-applyto-of-the-checklists).
3. **Three sections** — `Check when present`, `Do not claim without evidence`, `Cite as` (point at a reference block in `traceability.instructions.md`). Mirror the structure of the existing checklists.
4. **If a new citation form is needed**, add a reference block to `traceability.instructions.md`.
5. **Marker routing** — add a row to the Domain checklists table in `simple-agents/.github/agents/cobol-analyst.agent.md` with the content marker(s) that should trigger the new checklist.
6. **Validate** — see Validating a change below.

## Playbook: modify an existing instruction file

1. **Identify the canonical location.** If the rule exists in `copilot-instructions.md` **and** in a sub-file, decide which should carry the authoritative definition; the other should pointer-link.
2. **Edit in place.** Preserve the existing section structure; do not reorder sections without a reason.
3. **Check cross-references.** If you rename a section or term, grep the toolkit for the old name.
4. **Check `applyTo` is still correct**, if the file is auto-attached.
5. **Validate.**

Risk sliders by file:

- `copilot-instructions.md` loads on every request. Changes are high-impact — verify no regression on at least one existing prompt.
- `analysis-output.instructions.md`, `project-output.instructions.md`, `traceability.instructions.md` load whenever outputs are written. A format change ripples to every analysis file created afterward.
- Domain checklists load only when the marker appears. Changes affect only the matched artifact type.

## Playbook: delete an instruction file

1. **Confirm nothing references it.** Grep `simple-agents/.github/` for the filename. Expect references in `agents/cobol-analyst.agent.md` (marker table) and possibly in prompts' step text.
2. **Delete the file.**
3. **Remove the marker-table row** in `cobol-analyst.agent.md`.
4. **Remove or update any prompt that linked to it.**
5. **Validate** that no prompt now dangles with a dead link.

Common pitfall: removing the file but leaving an `applyTo` reference or a marker-table row elsewhere; the agent silently stops routing to the (now missing) checklist.

## Playbook: add a new prompt

1. **Create** `simple-agents/.github/prompts/<name>.prompt.md`.
2. **Frontmatter** — `name`, `description`, `argument-hint`, `agent: cobol-analyst`, `tools: ['read', 'search', 'edit', 'todo']`.
3. **Delegate to the agent** — the prompt body opens with "Follow the cobol-analyst agent: its Inputs, Workflow, Domain checklists, and Writing outputs apply here and are not repeated." Then declare the prompt-specific Input, Steps, Outputs, and Final answer sections.
4. **Do not duplicate the agent's workflow.** The prompt frames the task; the agent carries the discipline.
5. **Final answer section** must follow the chat-vs-file rule from [copilot-instructions.md](../simple-agents/.github/copilot-instructions.md) Style — summary + action items in chat, enumerations in the files.
6. **Validate** by typing `/` in Copilot Chat and running the prompt on a small member.

## Playbook: modify an existing prompt

1. **Preserve `agent: cobol-analyst`** and the delegation pointer at the top.
2. **Edit Steps** carefully — a step dropped is a workflow lost. Prefer tightening wording over removing sentences.
3. **Edit Final answer** to match the chat-vs-file rule: counts and action items in chat, detail in the files.
4. **Validate** by running the prompt on a small test member and comparing output to the pre-change baseline.

## Playbook: modify the agent

The agent carries the workflow for every prompt. Changes are high-impact.

1. **Preserve the Workflow sections** (Progressive context gathering, Analysis method, Impact classification, Existing analysis is a hypothesis, Full and partial mode, Challenge requirements). These are the invariants.
2. **Preserve the Response modes.** Even if specific wording is tightened, keep the five modes and their caveats.
3. **Preserve the Writing outputs rules and Change control.**
4. **Preserve the Domain checklists table.** Add rows; do not remove rows without also deleting the referenced checklist.
5. **Validate** by running at least two prompts (`/document-program` and `/analyze-change`) on a small test member.

## Playbook: modify `copilot-instructions.md`

The highest-impact single file. Loaded on every request.

1. **Preserve the top-level sections** — Scope, Evidence labels, No fabrication, Missing information, Conflicts, Fixed wording, Significant findings, Security, Style, Standards. Rewording within a section is fine; dropping a section is not.
2. **Preserve the French exception rule** unless the project has decided to retire multi-language support.
3. **Preserve the `Required next:` minimum code block.** Chat-only answers depend on it.
4. **Validate** by running one prompt and verifying evidence labels, `Required next:` format, and the chat-vs-file rule still work.

## Validating a change

Minimum validation (two minutes):

1. Reload the window (**Developer: Reload Window**).
2. Open Copilot Chat; verify `cobol-analyst` is still in the agent picker and the five prompts still appear under `/`.
3. Run `/document-program <small-member>` on a known-good test case. Check:
   - The chat starts with the output root path.
   - Every claim is labeled `Confirmed` / `Inference` / `Unknown`.
   - `Required next:` is formatted correctly if there are gaps.
   - The output file exists in the expected folder.
4. Open the output's **References**. The modified file(s) must appear.

Deeper validation (ten minutes):

- Run two different prompts on different members; verify both still work.
- Run a prompt with and without a `[SDEV]`-prefixed Zowe folder to confirm bracket-folder handling still works.
- Run a French request (e.g., `/document-program ZZPROG1 décrire son objectif`) and verify the French response and canonical French labels.
- Diff the output file against the pre-change baseline for the same input to spot regressions.

If any check fails, see [07-troubleshooting.md](07-troubleshooting.md) for the matching symptom. If the failure persists, revert (see below) and investigate.

## Reverting a change

1. If the change is not yet committed: `git restore <file>`.
2. If the change is committed but not pushed: `git reset HEAD~1` (soft) to review, or `git revert HEAD` to create a reversal commit.
3. If pushed: `git revert <commit>` and push. Never force-push to `main`.
4. After the revert, run the Minimum validation steps above to confirm the toolkit is back to the previous behavior.
5. Document the revert in the initiative's `CHANGES.md` under `docs/<initiative>/` with the reason.

## Common pitfalls

- **Frontmatter typo** — a missing or stray quote in `applyTo` makes the file silently ignored. Open **References** on the next answer to confirm attachment.
- **Rule duplicated in two files** — editing one copy leaves the other wrong. Grep before editing; move the second copy to a pointer-link.
- **Prompt duplicates agent workflow** — the prompt bloats and drifts from the agent over time. Trim to delegation + prompt-specific steps.
- **Domain checklist added, marker row forgotten** — the agent never routes to the new checklist unless the model guesses from the description. Add the row.
- **Instruction file deleted, references left behind** — markers point to a missing file; the agent reports it or silently skips.
- **Validation skipped** — the change compiles (there is no compile) and may look right in `git diff`, but Copilot's behavior differs. Always exercise the change in Chat.
- **Hidden French-only break** — if you edit `copilot-instructions.md`, test both an English and a French request; the French path is easy to break because it is a conditional branch.
- **Chat-vs-file rule drift** — a modified prompt starts listing details in chat again. Diff the Final answer section against the pre-change version.

## When in doubt, ask

- If the change crosses more than one playbook (e.g., new prompt + new instruction file + new rule), split into two commits so each is independently reversible.
- If the change weakens a rule (e.g., allows `Inference` where `Confirmed` was required), stop and request review from another maintainer.
- If the change is intended as an experiment, put it in a separate initiative under `docs/` with a tracker (see the pattern in `docs/skills-experiment/`), not directly in `simple-agents/.github/`.

## Checklist before you commit

- [ ] The change is on a branch, not `main`.
- [ ] Only the files you intended to change are modified (`git status`).
- [ ] References in **References** list all expected files on a test run.
- [ ] Evidence labels still appear on every claim.
- [ ] `Required next:` still formats correctly when there are gaps.
- [ ] Chat answers follow the chat-vs-file rule.
- [ ] If you added, modified, or deleted a rule, you updated the initiative's `CHANGES.md` under `docs/<initiative>/` with before/after.
- [ ] If you added a prompt, instruction, or checklist, you updated the relevant table in `README.md` (repository root) if it names files.
