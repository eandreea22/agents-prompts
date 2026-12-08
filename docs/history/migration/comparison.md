# Comparison — simple-agents vs. copilot-skills-lab

> **Archived 2026-12-08.** On 2026-12-08 the Agent Skills set moved to the repository root and `simple-agents/` was removed; it stays in git history.
> Paths named below, such as `simple-agents/...` and `copilot-skills-lab/...`, no longer exist. The body is kept unchanged as a record of the earlier initiative.

Side-by-side evaluation of the two patterns against the dimensions in `task.md` Phase 9. The lab is **not** a strict improvement; this document names the dimensions where production remains preferable.

## 1. Maintainability

| Aspect | simple-agents | copilot-skills-lab | Preference |
|---|---|---|---|
| Surface area | 17 files | ~50 files | **simple-agents** for small teams; lab for large teams with specialization. |
| Change blast radius | Agent file change affects every prompt | Skill change affects only that skill's callers | **lab** |
| Readability | One agent, one chain of thought | Five skills, orchestrator, references, templates | **simple-agents** on first read; **lab** on specialized read. |
| Onboarding cost | ~2 hours (one agent, five prompts, 11 instructions) | ~4–6 hours (orchestrator + skill pattern + per-skill knowledge) | **simple-agents** |

**Verdict:** maintainability is a wash. The lab is maintainable in a different way — per-component rather than holistic. For teams that will add many specialized workflows, that's an advantage. For stable teams, the surface-area increase is a cost without a return.

## 2. Duplication

| Aspect | simple-agents | copilot-skills-lab |
|---|---|---|
| Evidence rules | In copilot-instructions.md + mentioned in each prompt. Minor restatement in some prompts (now resolved). | In `shared/references/evidence-rules.md`; every skill references it. No duplication. |
| Required-next format | In copilot-instructions.md (minimum) + traceability.instructions.md (full). Deliberate dual-location for chat-only answers. | In `shared/templates/required-next-format.md` only (numbering, "where it appears" and the question body merged there). Single home. |
| Finding format | In copilot-instructions.md pointer + traceability.instructions.md detail. | In `shared/templates/finding-format.md`; skills reference it. No duplication. |

**Verdict:** both approaches have **small, deliberate duplications**. The lab is cleaner in principle but introduces its own split (shared/ vs. skill-local). Difference is marginal.

## 3. Context size per request

Measured in loaded Markdown lines; actual token cost scales with content.

| Scenario | simple-agents loaded context | copilot-skills-lab loaded context |
|---|---|---|
| `/document-program ZZPROG1` — plain COBOL batch, 2 copybooks, 0 CICS/DB2/MQ | ~400 lines (copilot-instructions + agent + prompt + cobol.instructions + analysis-output + traceability) | ~250 lines (orchestrator + prompt + cobol-analysis SKILL + cobol-rules reference + 1 shared reference + 1 template) |
| `/document-program ZZPROG1` — CICS + DB2 + MQ + copybooks | ~550 lines (adds cics + db2 + mq instructions) | ~400 lines (adds `shared/checklists/db2.md`, `cics.md`, `mq.md`) |
| `/project-analysis <5-artifact change>` | ~700 lines (adds project-output) | ~500 lines (adds impact-analysis skill + documentation-generation references) |
| Simple chat question, no files | ~250 lines (copilot-instructions + agent + no prompt required) | ~90 lines (orchestrator only, no skill activated) |

**Verdict:** **lab wins on context size for simple requests; margin narrows for complex requests.** The real win comes from the progressive-disclosure principle — on average, the lab loads 30–40% less than production. **However**, this depends on Copilot's agent runtime actually honoring on-demand reads. Not validated end-to-end.

## 4. Discoverability

"If I want to understand how the agent handles X, where do I look?"

| X | simple-agents | copilot-skills-lab |
|---|---|---|
| The evidence model | `copilot-instructions.md` Evidence labels section | `shared/references/evidence-rules.md` |
| COBOL review rules | `cobol.instructions.md` | `.github/skills/cobol-analysis/references/cobol-rules.md` |
| How CALL statements resolve | Scattered: cobol.instructions.md (brief) + no dedicated file | `.github/skills/cobol-analysis/references/call-resolution.md` (dedicated) |
| How a dependency is reused on a re-run | Agent's Workflow step 4 (added recently) | `.github/skills/cobol-analysis/SKILL.md` step 4 + reused across skills |
| How JCL condition handling works | `jcl.instructions.md` (brief) | `.github/skills/jcl-analysis/references/condition-handling.md` (dedicated) |

**Verdict:** **lab wins on discoverability** when the user knows the question kind. Each concern has a dedicated file. simple-agents concentrates the knowledge; lab spreads it. Spreading helps when the specific concern is clear, hurts when the user doesn't know where to start.

## 5. Predictability

"If I invoke the same prompt twice with similar inputs, does the agent follow the same path?"

| simple-agents | copilot-skills-lab |
|---|---|
| High. The agent carries the full workflow; the only variability is which domain checklists get read (by marker). | Medium. The orchestrator picks the entry skill; skills escalate to each other. Routing can diverge if the request content is ambiguous. |

**Verdict:** **simple-agents wins on predictability.** Routing is a new failure mode in the lab. If the user asks "analyze ZZPROG1", the production agent runs the workflow uniformly; the lab's orchestrator must decide which entry skill, and the entry skill decides what to escalate.

## 6. Reuse

"Can the same workflow fragment be applied in multiple contexts?"

| simple-agents | copilot-skills-lab |
|---|---|
| Low. The agent is monolithic. Prompts reuse the agent, but there is no mechanism to reuse a *portion* of the agent's workflow in a different context. | High. The `impact-analysis` skill is called by `analyze-program`, by `impact-analysis` directly, and by future prompts without duplication. `copybook-analysis` is called whenever a copybook needs layout work. |

**Verdict:** **lab wins on reuse.** If the workflow set grows, reuse becomes essential; simple-agents starts duplicating.

## 7. Complexity

| simple-agents | copilot-skills-lab |
|---|---|
| Low: 1 agent file + 5 prompts + 11 instructions = 17 files. Each file has a clear role. | Medium–high: 1 orchestrator + 3 prompts + 5 skill folders (each with references, templates, examples) + shared = ~50 files. The layer pattern must be understood. |

**Verdict:** **simple-agents wins on complexity.** Fewer concepts, fewer files, no orchestration logic to debug.

## 8. Migration risk

Risk of breaking the production implementation if the lab is adopted.

| simple-agents (today) | copilot-skills-lab (if adopted) |
|---|---|
| Zero migration risk — production. | **High** on day 1: the orchestrator's routing has not been validated against real Copilot runs. The evidence contract across five skills has not been exercised end-to-end. |

**Verdict:** **simple-agents wins on migration risk until lab validation.** Any migration must be staged (see `recommendations.md` → Safe Migration Sequence).

## 9. Expected Copilot compatibility

Both patterns use Markdown and the Copilot agent/prompt/instruction mechanics. The lab's novel element is **progressive disclosure** — asking the agent to lazy-load references based on conditions in SKILL.md.

| simple-agents | copilot-skills-lab |
|---|---|
| Proven. In production use. | **Unproven.** The lazy-load pattern depends on Copilot's agent runtime respecting conditional reads. If Copilot pre-fetches aggressively, the context-size advantage disappears. |

**Verdict:** **simple-agents wins on compatibility until the lab is validated.**

## Where production remains preferable

- When the team has three to seven workflows and does not plan to add many more.
- When predictability of routing is more important than modularity.
- When onboarding cost matters.
- When Copilot's agent runtime cannot be relied on for lazy-load discipline.
- When the audit trail "one agent, one file" is operationally valuable.

## Where the lab may be preferable

- When the workflow set is growing and will reach 10+ prompts and 5+ specialized domains.
- When different parts of the workflow need to evolve on different cycles.
- When context-size pressure (not just savings) is the dominant constraint.
- When Copilot's agent runtime is empirically shown to honor on-demand reads.

## Honest summary

The lab is a credible alternative, not a strict improvement. The dimensions where it wins (reuse, discoverability for specialists, context on simple requests) are real but partially contingent on Copilot behavior that has not been validated. The dimensions where production wins (predictability, complexity, migration risk, onboarding) are durable advantages that do not go away.

Recommendation: **do not migrate wholesale.** See `recommendations.md` for the staged alternative.
