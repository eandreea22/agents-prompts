# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

A GitHub Copilot customization repository for evidence-based COBOL/mainframe analysis, opened as the VS Code workspace folder itself. It holds one thin router agent (`orchestrator`), 9 prompts, 8 skills, and shared rules. There is no build system, test suite, linter, or dependency to install: every change is Markdown that alters Copilot Chat behaviour. Optimize for GitHub Copilot in VS Code, never for Claude Code; no Claude-specific syntax in the files below.

## Layout

- `.github/copilot-instructions.md` - global rules, attached to every request.
- `.github/agents/orchestrator.agent.md` - the router. Its table has exactly one row per skill.
- `.github/prompts/` - `analyze-program`, `generate-documentation`, `impact-analysis`, `generate-ctd` (writes `ctd.md`, the CTD, when the index records `Set type: ctd`), `plan-tests` (`test-planning` derives the plan, then `documentation-generation` writes the `tests/` files), `consolidate-documents` (`knowledge-consolidation` organises a folder of application documents, then `documentation-generation` writes the set under `retro/<APP>/`), `retro-start`, `retro-continue` and `retro-status` (the retro code phases: `trace-dependencies` extracts, `documentation-generation` writes; `retro-status` writes nothing).
- `.github/skills/<name>/` - `cobol-analysis`, `copybook-analysis`, `jcl-analysis`, `impact-analysis`, `test-planning`, `documentation-generation`. Each is `SKILL.md` plus optional `references/`, `templates/`, `examples/`.
- `shared/` - `references/`, `checklists/`, `templates/`, `terminology/`: rules used by two or more skills. `references/jcl-rule-proposals.md` holds the company JCL rule protocol; the store itself is `.github/skills/jcl-analysis/references/jcl-local-rules.md`.
- `skill-template/` - the scaffold for a new skill. It stays outside `.github/skills/`.
- `samples/` - synthetic COBOL, JCL, copybooks and documents: the test material for exercising the skills. `samples/README.md` is the answer key, so never hand it to the agent under test.
- `docs/` - research and planning; `docs/history/` is a frozen archive of the earlier initiative.

## Rules that must not be weakened

- Exactly three evidence labels: Confirmed, Inference, Unknown, with a 0-100 confidence score on Inference.
- No fabrication: never invent programs, copybooks, JCL, datasets, DB2 objects, business rules, or return codes. Name missing artifacts explicitly.
- Every answer with gaps ends in a `Required next:` block, `Blocking` items before `Non-blocking`.
- Fixed wording: `To be confirmed` for Unknown values; `Not validated in the current environment.` for anything not validated.
- `Implemented`, `Reviewed`, `Compiled`, `Tested`, `Production validated` have distinct meanings and are never interchanged.

## Invariants

- `documentation-generation` is the only skill that writes files, and only behind its guard: a prompt declaring `Writes files: yes`, or an explicit user request to write, save, update or revalidate files. `Confirm rule <ID>` and `Reject rule <ID>` are such a request, and take the rule branch in its Step 3.
- All other skills are read-only, answer in chat, and end with a single `Suggested next: <skill> - <reason>` line.
- No automatic chaining. A skill suggests the next one; it never runs it.
- One skill per request.
- A rule used by two or more skills lives once in `shared/` and is referenced by path, never copied.
- Every backticked path in `.github/**` and `shared/**` is relative to the repository root. No parent-directory (dot-dot) paths.
- No Markdown links to optional material in skill or agent files: a link may be attached eagerly and defeat progressive disclosure. Reference such files as backticked paths.
- `.github/` and `shared/` are context only: never evidence, never an output location. The single output exception is the JCL rules store, `.github/skills/jcl-analysis/references/jcl-local-rules.md`, appended to one confirmed entry at a time. It is still never evidence: a stored rule supports `Inference` at most, never `Confirmed`.
- `.github/` is also GitHub's metadata folder, so workflows and CODEOWNERS go beside `skills/`, never inside it.

## Verifying a change

Run the static checks in `ADDING-A-SKILL.md#static-validation` from the repository root, then the test scenarios in `ADDING-A-SKILL.md#test-scenarios`. Check that SKILL.md frontmatter holds only `name` and `description`, that `name` equals the folder name, that the router table matches `ls .github/skills`, and that the budgets hold (SKILL.md 120 lines, references 150, agent body 100, `copilot-instructions.md` 80). English, LF line endings.

## Read next

`docs/HANDOFF.md` for the current state and history of the work, `README.md` for setup and the daily flow, `GUIDE.md` for the design rationale, `architecture.md` for the loading model, `ADDING-A-SKILL.md` for adding or changing a skill, `READING-OUTPUTS.md` for interpreting analysis output.
