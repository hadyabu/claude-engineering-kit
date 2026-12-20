# Claude Engineering Kit

A small, project-level workflow for Claude Code. Give Claude a task in plain language. It reads the project’s lessons, follows the affected path, makes the smallest useful change and reports what it verified.

**One workflow · Markdown lessons · One optional review command · No dependencies or hooks**

## Try it on a real bug

> A retry sends the same notification twice. Find the smallest fix and show how you verified it.

The workflow asks Claude to trace the retry, reproduce the duplicate safely, and check both outcomes. Repeating the same event should send once. A genuinely new event should still go through.

## Install in a project

[Download the repository ZIP](https://github.com/moaadkh/claude-engineering-kit/archive/refs/heads/main.zip) and extract it **outside** the target project. Review the files before trusting them.

1. Copy [CLAUDE.md](CLAUDE.md) to the project root. If one already exists, merge the workflow into it by hand, preserving project instructions.
2. Copy [lessons/](lessons/) beside it. Inspect existing files first. If that directory has a different purpose, use a dedicated directory and update the discovery path in the workflow.
3. Optionally copy the [engineering-review](.claude/skills/engineering-review/SKILL.md) skill directory into `.claude/skills/`. Preserve any existing skills. Keep the MIT notice with redistributed copies.

Audit requirements need separate approved tooling. No audit tool is installed or executed by copying this kit.

Start a fresh Claude Code session in the project. Use `/memory` to check the project instructions. Ask “List the lesson files you found and explain which apply to reviewing a slow search. Make no changes.” Verify the paths against the folder.

## Use it

| Request | Expected behavior |
| --- | --- |
| “Fix the misspelling in this CLI message.” | Edit the text and check the output. Skip architecture planning. |
| “Make our checkout work on phones.” | Preserve the backend contract. Design for touch and verify the running layout, keyboard and error states. |
| `/engineering-review staged changes` | Inspect the staged diff and report concrete risks with locations, impact and a focused check. |

## How the pieces work together

| Engineering question | Guidance |
| --- | --- |
| What must this solve, and what should stay simple? | [System design](lessons/system-design.md) · [Clean code](lessons/clean-code.md) |
| Where can it fail, leak data or waste work? | [Security](lessons/security.md) · [Performance](lessons/performance.md) |
| Can people use it on their actual screens? | [Frontend design](lessons/frontend-design.md) |
| How do we check it without exhausting machines or budgets? | [Resources](lessons/resource-management.md) · [CI](lessons/continuous-integration.md) |
| What would prevent a meaningful repeat failure? | [Learning](lessons/learning-from-mistakes.md) |

Add a reviewed Markdown file anywhere under `lessons/`, including subdirectories. No registration step. Keep this directory small. Claude is instructed to read every lesson, so each addition costs context. Keep lengthy references elsewhere.

Discovery and read-only review are instructions to the model. They rely on file access and do not enforce permissions. Use host controls, required checks and human approvals for enforcement. See Claude Code’s [memory](https://code.claude.com/docs/en/memory) and [skills](https://code.claude.com/docs/en/skills) documentation.

## Project

[Contributing](CONTRIBUTING.md) · [Comparison](docs/comparison.md) · [MIT license](LICENSE)

Independent community project. The workflow draws inspiration from [Forrest Chang’s Karpathy guidelines](https://github.com/forrestchang/andrej-karpathy-skills). References remain under their respective licenses. No affiliation with Anthropic.
