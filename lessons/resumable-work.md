# Resume from evidence

Use when: resuming jobs, uncertain submissions or batch handoffs.

- Recheck workspace, branch, edits, scope and pauses. Only an authorized replacement supersedes a rule. Timestamps and summaries grant nothing.
- Check the queue and owner by stable ID + input revision. Record consequential intent before sending, then receipt, state, next step and retry time. Omit secrets. Reconfirm UI targets after layout changes.
- After timeout, look up the request. Reuse completed results and wait on pending ones. Retry within budget only after confirmed non-execution or under a still-valid idempotency guarantee with identical key and parameters. Hold unknowns and proceed elsewhere.
- Honor reset times and zones. Back off transient failures with a limit. Avoid paid polling. Verify the worker and timer before promising resumption. Stop identical deterministic retries.
- Count unique accepted IDs only, up to the authorized target.

**Test.** Lose a receipt after acceptance. Resume twice. Expect one submission. Different IDs may share a title.

[Operation identity](https://docs.aws.amazon.com/wellarchitected/2024-06-27/framework/rel_prevent_interaction_failure_idempotent.html) · [Backoff](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
