# Build for Performance from Day One

Use when: designing runtime work or diagnosing latency, rendering or throughput.

**Before implementing a feature, define what triggers work, who owns it, and when it stops.**

## Before coding

- Pick the most important user journeys. Set measurable limits for response time, calls per action and resource use under realistic load.
- Trace each action from input to result. Give each responsibility one owner. Reuse existing logic before adding another implementation.
- Separate work required for the result from work that can wait. Recompute only when an input that affects the result changes.

## While building

- Combine equivalent reads only within the same permission and data scope. For services and batch jobs, bound fan-out, queue depth and retries. Cancel obsolete work, ignore stale responses and preserve deliberate retries.
- When resources are contested, let optional work yield to the user’s action. Resume safely without jumps, lost updates or bursts of deferred work. Release timers and listeners when done.
- Keep layouts stable as data arrives. Update only what changed and draw only what users can see.
- Add caches only for measured needs. Define size limits, expiry, invalidation and privacy boundaries first.

## Measure and isolate

1. **Establish a baseline.** Record the revision, build mode, environment and workload. Measure the user-visible outcome, including stalls and slow outliers, on a representative system.
2. **Test competing explanations.** In isolation, vary one suspected cost at a time. Compare under matched conditions. Flag differences in load or environment. Drop unsupported ideas.
3. **Choose the smallest fix.** First try eliminating, narrowing or rescheduling work through its existing owner. A faster experiment with a feature disabled shows potential. It does not prove the finished fix.
4. **Verify the integrated result.** Repeat the affected journey with required features enabled. Check interruptions, recovery, idle cost and sustained resource use. Confirm visible trade-offs with the user. Protect critical limits with focused regression checks.

**Stop when the target is met and behavior, accessibility, privacy and quality are preserved.**
