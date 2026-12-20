# Prevent Repeat Mistakes

**Make the next correct action easier. Measure progress by fewer repeat failures and less rework.**

## Decide what deserves a lasting change

- Skip harmless slips, expected test failures and style preferences. Record material, repeatable errors, including review findings that would otherwise have shipped or produced a false report.
- Act on recurring errors, costly rework, misleading results and credible risks to users, data or permissions. For serious incidents, contain the impact, notify the owner and follow the project's reporting rules.

Before committing, record material mistakes in the existing project record with cause, impact, correction, prevention and evidence. Add and verify the guard. Follow the required schema and run its validator before reporting. If blocked, keep the issue open and surface the missing safeguard. Reserve “prevented” for an executable guard observed catching the defect. Only the owner can accept residual risk.

## Fix the reason it escaped

1. Identify the first wrong decision and what allowed it. Search relevant code, checks and prior decisions for the same cause.
2. Choose the smallest durable fix. Remove the invalid state, improve a default, add a focused regression test or put an existing check directly in the normal workflow.
3. For agent judgment errors, turn the real example into a small evaluation with a clear expected outcome. Check the result without prescribing every intermediate step.
4. Where safe, show that the original failure is caught and a valid case still passes. If the mistake returns, find how the safeguard was missed, bypassed or ineffective and strengthen it in place.

**Example.** Two workspaces share a port. A benchmark measures the wrong server. Make the benchmark verify the running revision before collecting results. A reminder can be skipped.

## Keep memory small

- Let a clear test or automated safeguard carry the lesson. Add prose only when future decisions still require context or reporting is mandatory.
- Change persistent instructions only with approval. For reusable judgment, propose a change to the closest existing guidance in one sentence. **When [trigger], do [action], because [risk].** Keep project specifics local. Exclude secrets and personal data.
- Merge duplicates and retire obsolete advice during authorized maintenance. Avoid per-incident lesson files, separate documentation pushes and unrelated test runs. Follow required audit policies.

## References

[OpenAI — agent workflows](https://openai.com/index/harness-engineering/) · [Anthropic — agent evaluations](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) · [Claude Code — memory](https://code.claude.com/docs/en/memory) · [Google SRE — incident criteria](https://sre.google/sre-book/postmortem-culture/)
