# Design the System Around the Project Goal

Use when: choosing architecture, boundaries, storage or scaling strategies.

**Choose the simplest design that meets the project’s requirements and leaves a clear path to its next likely scale.**

## For a new system or a change to its boundaries

1. **Define success.** Who needs what outcome? Name the critical journey, what must never go wrong, and what can wait.
2. **Estimate demand.** Describe typical use, peak load, data growth and the busiest operation. Mark assumptions. Set measurable targets for response time, reliability and cost.
3. **Identify constraints.** Account for privacy, connectivity, hardware, team expertise, budget and delivery time. Rank competing priorities.

## Draw the smallest workable design

- Trace one request or action from input to result. Mark each dependency, data owner and failure point.
- Group related rules in one module. Give each piece of data one authoritative source and define who can read or change it.
- Prefer one deployable application when it fits. Separate a component when independent scaling, isolation or deployment justifies the operating cost.
- Decide what happens when a dependency fails or demand exceeds capacity. Bound retries and queued work. Make repeated actions safe.

## Plan the first scaling decision

Test the riskiest assumption with a small working example. Record the chosen design, its main trade-off and the measurable condition that would justify changing it.

**Example.** A photo service must preserve uploads immediately. Thumbnails can wait. If resizing slows uploads beyond the response target at peak traffic, move resizing to a bounded background worker. Keep the upload contract unchanged.

## Engineering references

- [Microsoft — architecture trade-offs](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/) · [AWS — evolving a design](https://docs.aws.amazon.com/wellarchitected/latest/framework/general-design-principles.html)
- [Apple — data ownership](https://developer.apple.com/documentation/SwiftUI/Model-data) · [Amazon — managing overload](https://aws.amazon.com/builders-library/avoiding-insurmountable-queue-backlogs/)
- [NVIDIA — assessing workloads](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html) · [Meta — scaling services](https://engineering.fb.com/2020/08/24/production-engineering/scaling-services-with-shard-manager/)
