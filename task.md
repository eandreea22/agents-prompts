# Goal

Preserve the current GitHub Copilot implementation exactly as it exists today while creating a completely isolated experimental skills-based architecture that can be evaluated alongside the existing approach.

The current implementation must remain fully functional and unchanged after this task is completed.

---

# Critical Constraints

## Existing Implementation Is Production

Treat the current Copilot setup as stable and production-ready.

You may inspect and analyze existing files, but you must not:

* modify existing files
* rename existing files
* move existing files
* delete existing files
* overwrite existing files
* refactor existing files

Do not modify:

```text
.github/
.vscode/
src/
docs/
```

or any other existing repository content.

---

# Phase 1 — Inventory and Architecture Discovery

Before creating anything:

1. Inspect the existing Copilot implementation.

2. Identify:

   * agents
   * prompts
   * instruction files
   * global Copilot instructions
   * reusable templates
   * reference material
   * duplicated instructions
   * embedded workflows
   * dependencies between prompts, agents, and instructions

3. Produce an internal architecture map.

4. Identify:

   * actively used files
   * reusable knowledge
   * duplicated rules
   * candidate workflows that could become skills

Do not modify anything during this phase.

Use the current implementation as a source of requirements only.

---

# Phase 2 — Preserve Existing Work

Create a snapshot area:

```text
simple-agents/
├── prompts/
├── agents/
├── instructions/
└── README.md
```

Copy existing Copilot assets into this area when safe:

* prompt files
* agent files
* instruction files
* templates
* supporting documentation

Prefer copying rather than moving if there is any risk of breaking references.

The README should explain:

* this is a preserved snapshot
* it represents the original implementation
* it exists for comparison with the skills experiment

The original implementation must remain untouched.

---

# Phase 3 — Create Experimental Skills Lab

Create a completely isolated experimental area:

```text
copilot-skills-lab/
├── README.md
├── architecture.md
│
├── agents/
│   └── orchestrator.agent.md
│
├── prompts/
│   ├── analyze-program.prompt.md
│   ├── impact-analysis.prompt.md
│   └── generate-documentation.prompt.md
│
├── skills/
│   ├── cobol-analysis/
│   │   ├── SKILL.md
│   │   ├── references/
│   │   ├── templates/
│   │   └── examples/
│   │
│   ├── copybook-analysis/
│   │   ├── SKILL.md
│   │   ├── references/
│   │   ├── templates/
│   │   └── examples/
│   │
│   ├── jcl-analysis/
│   │   ├── SKILL.md
│   │   ├── references/
│   │   ├── templates/
│   │   └── examples/
│   │
│   ├── impact-analysis/
│   │   ├── SKILL.md
│   │   ├── references/
│   │   ├── templates/
│   │   └── examples/
│   │
│   └── documentation-generation/
│       ├── SKILL.md
│       ├── references/
│       ├── templates/
│       └── examples/
│
├── shared/
│   ├── references/
│   ├── terminology/
│   └── templates/
│
├── migration/
│   ├── mapping.md
│   ├── comparison.md
│   └── recommendations.md
│
└── references/
    ├── glossary.md
    ├── cobol-rules.md
    ├── jcl-rules.md
    └── documentation-standards.md
```

Everything experimental must remain inside:

```text
simple-agents/
copilot-skills-lab/
```

Nothing outside these folders may be modified.

---

# Phase 4 — Skills Design Principles

Apply the following principles.

## 1. Small Core Skills

Each SKILL.md should contain only:

* purpose
* trigger conditions
* execution steps
* references to external material

Do not place large knowledge bases inside SKILL.md.

---

## 2. Separate Workflow From Knowledge

Skills define:

* what to do
* when to do it

References define:

* COBOL rules
* JCL rules
* copybook conventions
* standards
* terminology
* templates

---

## 3. Progressive Disclosure

Do not preload all knowledge.

Load information only when required.

Example:

```markdown
If copybook resolution is required, read:

references/copybook-resolution.md
```

Treat references as lazy-loaded context.

---

## 4. Explicit Execution Branches

Identify branches within workflows.

Example:

```text
Analyze Program
|
+-- COBOL Logic
|
+-- Copybook Dependencies
|
+-- JCL Relationships
|
+-- Data Structures
|
+-- Impact Analysis
|
+-- Documentation Generation
```

Branch-specific knowledge should remain outside the core skill whenever possible.

---

## 5. Strong Terminology

Use concepts only when they improve consistency:

* evidence-first
* source of truth
* dependency trace
* impact radius
* execution path
* progressive disclosure
* human-in-the-loop
* vertical slice

Avoid terminology used purely for style.

---

## 6. Human Checkpoints

Introduce confirmation steps only when assumptions could materially alter the result.

Avoid unnecessary interruptions.

---

## 7. Context Efficiency

Prefer:

* references over duplication
* modular workflows over monolithic prompts
* reusable components over repeated instructions

Keep instruction sets as small as possible while maintaining reliability.

---

# Phase 5 — Map Existing Work Into Skills

For each significant existing prompt, agent, or instruction file:

Determine whether it should become:

* a skill
* an agent
* a prompt
* a reference
* a template
* shared knowledge
* or remain unchanged

Do not automatically convert everything into skills.

Create:

```text
copilot-skills-lab/migration/mapping.md
```

Include:

| Existing File | Current Purpose | Proposed Equivalent | Reason |
| ------------- | --------------- | ------------------- | ------ |

Document rationale for every proposed transformation.

---

# Phase 6 — Consolidate Duplication

Identify duplicated:

* instructions
* terminology
* rules
* workflows
* templates

Extract shared experimental knowledge into:

```text
copilot-skills-lab/shared/
```

Do not modify the original implementation.

Clearly mark any copied or adapted material.

---

# Phase 7 — Build an Initial Prototype

Do not convert everything.

Implement only a representative subset.

Target approximately 3–5 high-value skills.

Candidate workflows:

* COBOL program analysis
* dependency tracing
* copybook analysis
* JCL relationship analysis
* impact analysis
* documentation generation

Choose based on the current repository.

Each implemented skill should include:

* SKILL.md
* references
* templates
* examples (only if useful)

Avoid empty placeholder folders.

---

# Phase 8 — Copilot Compatibility

The experiment is intended for GitHub Copilot.

Clearly distinguish between:

1. Skills
2. Agents
3. Prompts
4. Instructions
5. References
6. Templates

Create Copilot-compatible wrappers under:

```text
copilot-skills-lab/agents/
copilot-skills-lab/prompts/
```

These wrappers may orchestrate skills.

Do not activate or install them into `.github/`.

---

# Phase 9 — Comparison Report

Create:

```text
copilot-skills-lab/migration/comparison.md
```

Compare:

* maintainability
* duplication
* context size
* discoverability
* predictability
* reuse
* complexity
* migration risk
* expected Copilot compatibility

Do not assume the new architecture is superior.

Identify areas where the existing implementation remains preferable.

---

# Phase 10 — Migration Recommendations

Create:

```text
copilot-skills-lab/migration/recommendations.md
```

Organize recommendations into:

### Keep As-Is

Existing components that should remain unchanged.

### Convert Later

Components that would benefit from skills.

### Merge

Duplicated capabilities that could eventually be consolidated.

### Do Not Migrate

Components where conversion adds unnecessary complexity.

### Safe Migration Sequence

A staged migration plan that minimizes risk.

---

# Final Deliverables

Provide:

1. Architecture discovered in the existing repository.
2. Inventory of prompts, agents, instructions, and references.
3. Files created under `simple-agents/`.
4. Files created under `copilot-skills-lab/`.
5. Skills implemented.
6. Major duplications identified.
7. Migration mapping.
8. Comparison report.
9. Migration recommendations.
10. Risks, limitations, and GitHub Copilot considerations.

The final repository should conceptually look like:

```text
existing repository
│
├── .github/
│   └── EXISTING IMPLEMENTATION (UNTOUCHED)
│
├── existing project files
│   └── UNTOUCHED
│
├── simple-agents/
│   └── SNAPSHOT OF CURRENT APPROACH
│
└── copilot-skills-lab/
    └── EXPERIMENTAL SKILLS ARCHITECTURE
```

The existing implementation must continue working exactly as before when the task is complete.
