---
name: <skill-name>
description: "Use when <problem the user has> (<content markers, e.g. PROGRAM-ID, //name JOB, EXEC SQL>): <typical asks, comma-separated>. Read-only; answers in chat. Do not use for <neighbouring problem> (use <other-skill>), <second neighbouring problem> (use <other-skill>)."
---

# <skill-name>

Guidance: copy this folder to `.github/skills/<skill-name>/`, rename nothing else, then replace every `<...>` placeholder and delete every "Guidance:" line. `name` must equal the folder name (kebab-case). Frontmatter holds ONLY `name` and `description`; no `triggers:` or other keys.

Guidance: description formula, at most 1024 characters (aim for 600 or fewer): "Use when <problem + content markers + typical asks>. <Read-only; answers in chat. | Writes files only when a prompt declares Writes files: yes or the user explicitly asks to write, save or update files.> Do not use for <X> (use <skill>), ..." The "Do not use" clause must name every neighbouring skill whose scope overlaps. Check the disjointness table in `ADDING-A-SKILL.md` before writing it.

## Purpose

Guidance: at most 4 lines. Say what problem the skill solves and state either "Read-only; answers in chat." or "Writer; writes files only when the write guard passes."

<One to four lines.>

## Inputs

Guidance: do not restate input rules. Point to the shared file and add only what is specific to this skill.

- Follow `shared/references/workspace-inputs.md` (raw source first, `documents/` Markdown-first, type by content, search coverage).
- <Skill-specific input, e.g. "The subject is one <artifact type> named by the user.">

## Steps

Guidance: numbered, imperative, one action per step. Make every optional read conditional on a content marker: "If <marker>, read `<path>`." Paths are backticked and relative to the repository root (`.github/skills/...` or `shared/...`). No parent-directory (dot-dot) paths and no Markdown links. Never add a step that runs another skill; suggest it in the Output instead.

1. Read the subject's raw source in full.
2. <Step.>
3. If <content marker>, read `<.github/skills/<skill-name>/references/<file>.md | shared/checklists/<domain>.md>`.
4. Label every claim per `shared/references/evidence-rules.md`.
5. List missing artifacts per `shared/templates/required-next-format.md`.

## Stop and ask points

Guidance: only where a user decision materially changes the result. Ask one question, then stop.

- No subject named, or the name matches more than one artifact: ask which one.
- <Skill-specific checkpoint, or delete this line.>

## Output

Guidance: describe the chat answer shape. A read-only skill answers in chat only. A writer lists the files it wrote. The last line is always a single suggestion; never run the suggested skill automatically.

- <Section 1 of the chat answer.>
- <Section 2 of the chat answer.>
- `Required next:` items per `shared/templates/required-next-format.md`.
- Last line: `Suggested next: <skill> - <reason>`

## References

Guidance: read on demand only. Backticked paths relative to the repository root, one per line, with the condition that triggers the read. No Markdown links (a link may be attached eagerly). A rule used by two or more skills belongs in `shared/`, never copied here.

- `shared/references/evidence-rules.md` - always, before labelling claims.
- `shared/references/no-fabrication.md` - always.
- `shared/references/workspace-inputs.md` - when locating the subject or its dependencies.
- `shared/templates/required-next-format.md` - before writing `Required next:`.
- `.github/skills/<skill-name>/references/<file>.md` - <condition>.

## Hard constraints

Guidance: keep to the invariants. Pick ONE of the two write lines and delete the other.

- Read-only: never create, edit or delete files. Suggest `documentation-generation` when the user wants files.
- Writer: write only when a prompt declares `Writes files: yes` or the user explicitly asks to write, save or update files; otherwise answer in chat.
- Never invent programs, copybooks, JCL, datasets, DB2 objects, business rules or return codes; name missing artifacts explicitly.
- Use only the labels Confirmed, Inference and Unknown (0-100 confidence on Inference).
- Do not run another skill; end with `Suggested next:`.
- Keep this file at 120 lines or fewer and each reference at 150 lines or fewer.
