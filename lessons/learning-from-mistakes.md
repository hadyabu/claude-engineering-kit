# Prevent Repeat Mistakes

Use when: a consequential or recurring mistake needs prevention.

**Make the next correct action easier. Measure progress by fewer repeat failures and less rework.**

## Retrieve prior decisions

- Check the project’s required reading first. For long histories, use the index or search by subsystem, failure mode, affected paths and related IDs. Read matching entries in full, including linked corrections. Check current code and guards before reusing advice.
- If search misses, broaden to related terms. Never infer safety from zero matches. If a required full read is infeasible, report the gap and request an approved alternative.

## Decide what deserves a lasting change

- Skip harmless slips and expected test failures. Record material errors, recurring failures and costly near misses. For incidents, contain harm, notify the owner and follow the reporting policy.
- Before committing, use the existing record and required validator. Capture cause, impact, fix, prevention and evidence once. Keep missing safeguards open. Only the owner can accept residual risk.

## Fix the reason it escaped

1. Identify the first wrong decision and what allowed it. Search relevant code, checks and prior decisions for the same cause.
2. Choose the smallest durable fix. Remove the invalid state, improve a default, add a focused regression test or put an existing check directly in the normal workflow.
3. For agent judgment errors, turn the real example into a small evaluation with a clear expected outcome. Check the result without prescribing every intermediate step.
4. Claim prevention only after a guard catches the original failure and permits a valid case. If the mistake returns, find how the safeguard was missed, bypassed or ineffective and strengthen it in place.

**Example.** Two workspaces share a port. A benchmark measures the wrong server. Make the benchmark verify the running revision before collecting results. A reminder can be skipped.

## Keep memory small

- Let a clear test or automated safeguard carry the lesson. Add prose only when future decisions still require context or reporting is mandatory.
- Change persistent instructions only with approval. For reusable judgment, propose a change to the closest existing guidance in one sentence. **When [trigger], do [action], because [risk].** Keep project specifics local. Exclude secrets and personal data.
- Merge duplicates and retire obsolete advice during authorized maintenance. Avoid per-incident lesson files, separate documentation pushes and unrelated test runs. Follow required audit policies.

## References

[OpenAI — agent workflows](https://openai.com/index/harness-engineering/) · [Anthropic — agent evaluations](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) · [Claude Code — memory](https://code.claude.com/docs/en/memory) · [Google SRE — incident criteria](https://sre.google/sre-book/postmortem-culture/)
