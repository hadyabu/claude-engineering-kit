# Choosing a workflow

These projects take different approaches to AI-assisted engineering. Use the comparison to decide which parts fit your project.

| Project | What it emphasizes | Decision for this kit |
| --- | --- | --- |
| [Superpowers](https://github.com/obra/superpowers) | Staged skills for design, debugging, tests and verification | Keep explicit success checks and vary planning with risk. |
| [ECC](https://github.com/affaan-m/ECC) | Modular rules, agents, hooks and memory | Keep lessons modular. Leave enforcement to the host project. |
| [Karpathy Skills](https://github.com/multica-ai/andrej-karpathy-skills) | Concise guidance on assumptions, scope and simplicity | Keep the entry point short and avoid incidental edits. |
| [Anthropic Skills](https://github.com/anthropics/skills) | Official examples of task-specific skills | Use the native format for an explicit review command. |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Specialized design guidance and style selection | Require real layouts and content. Keep visual decisions product-specific. |
| [Spec Kit](https://github.com/github/spec-kit) | Specifications, plans and implementation tasks | Define observable success before large changes. Skip mandatory documents for small edits. |
| [gstack](https://github.com/garrytan/gstack) | Specialized engineering roles, review and QA | Separate static findings from claims that require execution. |

**Choose this kit** for a portable baseline in a new or existing project. It favors a small shared set of decisions across stacks. It has no orchestration engine, automatic policy enforcement, browser runner or design asset library. If a project already uses a framework, keep one workflow in charge and merge only missing guidance.

These are references, not bundled dependencies. Check licenses per repository and per skill before reusing material, especially the mixed terms in Anthropic’s collection.
