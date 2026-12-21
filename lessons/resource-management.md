# Own the resource lifecycle

Use when: allocating, reusing or retiring compute, storage, jobs or services.

**Leave no orphaned resources. Keep only what the next user, job or recovery needs.**

## Plan before allocating

- Reuse idle resources when isolation permits. Reconcile interrupted runs first. For anything that can persist, record project, task, owner, purpose, exact ID or path and retirement condition in existing labels or job records. Include child resources. Never log secrets.
- Classify each resource as disposable, reusable or persistent. Set size, lifetime and cost limits for caches, logs, captures and cloud services. Decide which evidence must survive and where.
- Before heavy work, check competing jobs, power, memory pressure and free space on hosts and devices. Reserve room for peak copies, transfers and recovery.

## Bound execution

- Count model calls, tool output, retries and delegated work against the same task budget. Reuse valid results. Preview a representative sample before a costly batch. If measured usage is available, separate fresh input, cache reads, cache writes and output when diagnosing cost. Skip routine accounting.
- Share one concurrency budget across agents, builds and tests. Verify port ownership. Increase parallelism only when throughput improves without sustained swapping, throttling or contention. Focus checks until inputs stabilize.
- Register teardown before setup. Capture IDs immediately. Use automatic expiry for disposable remote resources. Bound recordings by time and size, monitor growth and verify exit. Incomplete measurements are inconclusive.
- Isolate test databases by run or worker. Prefer temporary storage, migrations and synthetic seeds. Track volumes separately from containers. Keep production data out of local tests.

## Prove recovery before removal

- Verify authority, identity, resolved path, live users and downstream references. A name, age, detached status or matching hash alone proves neither ownership nor disposability. Preserve unique inputs and exact tool versions needed to rebuild.
- For unique data, require explicit approval and a tested, encrypted backup in a separate failure domain. Verify the actual restore. Before replacing originals with compressed copies, verify the decompressed bytes and dependent readers.
- Use worktrees only for isolation. Before normal Git removal, check locks, staged, unstaged, untracked and ignored files, retained references and commit recovery. Never force or prune broadly.

## Close every exit path

- On success, failure, cancellation or partial setup, restore settings and release authorized resources in reverse dependency order with native tools. Preserve the original error and report teardown failures. Test interrupted cleanup in reusable automation.
- Check remaining children and recurring charges. Measure free space before and after on the same volume. Separate logical size, allocated blocks and actual recovery. Avoid double-counting shared layers, clones and nested paths.
- Record exceptions only, with owner, reason and review date.

[Docker volumes](https://docs.docker.com/engine/storage/volumes/) · [Cache limits](https://docs.docker.com/build/cache/garbage-collection/) · [Git worktrees](https://git-scm.com/docs/git-worktree) · [GitHub artifact retention](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/remove-workflow-artifacts)
