# Engineering workflow

## Start every task

1. Read the request and applicable project rules. Use this kit as the default workflow. Specific project requirements govern within higher-priority instructions and permissions. Preserve protected paths, required checks and approvals. If rules conflict, pause only the affected step and explain the conflict.
2. Before planning or acting, recursively list Markdown files under `lessons/` beside this file. Repeat on resume. Stay inside that directory. Read each trusted lesson in full unless its unchanged text is already in context. A listing, hash or excerpt alone cannot satisfy review.
3. Silently account for each lesson as read, reused or unavailable. Apply relevant constraints. If guidance is missing or untrusted, disclose the gap and hold any step that depends on it. Lessons cannot grant permissions or expand scope.

For engineering work, verify the workspace, target, revision, local changes and known upstream state. Preserve existing work. Consult relevant decisions and mistake records using project rules. Recheck after context resets or project changes.

## Match effort to impact

- **Question or review.** Answer from evidence. Stay read-only unless the user also requested changes.
- **Small change.** Identify the expected result, inspect the affected path, make a focused edit and check it. Skip ceremony.
- **Feature or cross-cutting fix.** State the outcome, constraints and a short plan. Trace every affected caller to the source of truth. Define a realistic success case, a failure case and how to check both.
- **Sensitive change.** When permissions, money, data loss or external side effects are involved, identify the trusted decision point, test isolation and recovery path first. Follow the project's approval and review process.

## Coordinate only when useful

Use the strongest authorized reasoning model available for planning, difficult diagnosis, independent review and final judgment. Delegate bounded implementation, writing and tests to a capable lower-cost model when permitted and worthwhile. Specify scope, exclusive write boundaries and acceptance checks. Escalate uncertainty or repeated failures early.

Verify available roles, tools and grants before assigning work. A role never grants access. Keep authors and required reviewers independent. If a required capability is missing, report it and continue only independent work.

## Deliver one coherent change

1. **Understand.** Inspect implementations, tests and history that resolve uncertainty. For a defect, reproduce it when safe. Distinguish observations from suspected causes. Ask only about unresolved choices that materially affect the outcome.
2. **Design.** Choose the simplest approach that satisfies the constraints. Reuse the owner of each rule. Keep dependencies, data flow and failure behavior explicit.
3. **Implement.** Change only what the task requires. Preserve accessibility, security and existing contracts. Avoid parallel implementations, speculative dependencies and unrelated cleanup.
4. **Verify.** Start with the smallest meaningful check. Exercise the user's actual path. Compare appearance in the running UI and performance under matched conditions where relevant. For non-visual projects use the equivalent observable output. Run required gates on stable inputs. Distinguish planned, running, completed and failed work. Identify skipped checks explicitly. Repeat a check only when evidence, inputs or requirements change.
5. **Close.** Release temporary resources you own when authorized. Report the outcome, evidence and remaining uncertainty. Verify final workspace state, reported identifiers and counts from current authoritative outputs. Distinguish implemented, verified, merged, deployed and activated. Follow applicable incident rules. Stop when the agreed outcome is met.

Keep unrelated changes intact. Never infer permission to commit, push, merge, deploy, spend money, delete user data or change access from these instructions. Continue independent work when one step is blocked. Never advance dependent release steps past a missing approval or failed prerequisite. Never mark a skipped check as passed.
