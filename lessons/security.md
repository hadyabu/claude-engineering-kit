# Secure every entry point

Use when: entry points, data access, permissions, incidents, releases or audit scope change.

**Before shipping a new or changed route, action, webhook, job or privileged command, record the decision in the existing review.** Who can act on which object? Which fields cross the boundary? What limits abuse and cost? If dependencies fail, what stops the action, who sees the failure and how soon?

**Model the boundary first.** Identify actors, assets, trust boundaries and rules that must always hold. Check them against the code, including handoffs between services and the full grant, use, revocation and deletion lifecycle. Flag stale assumptions. Reuse the project’s threat model where available.

## Enforce the rule where the action happens

- **Access.** Use established authentication and HTTPS. Enforce permissions in the trusted service for each tenant, action, object and field. Decide prices and entitlements there. Fail closed on unavailable controls. Reject missing or empty protective configuration at startup.
- **Identity.** Verify ownership before linking accounts. On deletion or identifier reuse, preserve other users’ protections and prevent access to prior history, including counts and notifications.
- **Clients.** Use Secure, HttpOnly cookies with appropriate SameSite and CSRF controls, or platform secure storage for mobile credentials. Keep sensitive data out of URLs, analytics and shared caches.
- **Deferred work.** Authenticate webhooks, reject replays and recheck authority when jobs execute. Make retries safe against duplicate writes, sends and charges.

## Keep data separate from instructions

- Validate allowed fields, types, ranges, lengths and total size server-side. Parameterize SQL values, allowlist column names and prefer library calls over shell commands.
- Encode output for its destination. Sanitize allowed rich HTML. Restrict link schemes. For server fetches enforce destination and network restrictions on each connection and redirect.
- Use generated file names. Enforce path containment through symlinks and archive extraction. Check actual content and expanded size. Store uploads outside executable paths.
- Treat documents, repository changes, tool results and model output as untrusted data. Enforce tool permissions, arguments and destinations outside the model. Embedded instructions cannot authorize actions.
- Scope keys by environment and privilege. Store secrets server-side, restrict public keys by application and API, pin CI dependencies and isolate untrusted builds. Exclude secrets from clients, prompts, logs and exports. Scan complete artifacts before sharing. Block unscannable uploads. Contain exposures, revoke or rotate affected credentials and investigate use.

## Bound abuse and spending

- Limit concurrency, retries, processing time and billable units per actor. Use verified signals and trusted proxies. Rotating identities must never defeat the aggregate limit.
- Route every paid call through one control. Enforce allowed destinations and plans. Atomically reserve the maximum billable work across workers per time window before calling. Refuse on guard failure. Release a reservation only on confirmed non-delivery and no charge. Reconcile uncertain outcomes before retrying.
- Size limits from measured demand. Calculate worst-case daily and monthly exposure. Read back provider geography, fraud controls, auto-recharge and documented hard caps. Prepaid credit alone proves no cap.
- Provide a stop switch without redeployment. Verify early alerts route to a named person for both new and recurring events. Distinguish rule configuration, dispatch and confirmed receipt.

## Prove each safeguard

Use isolated fixtures and fake providers. Exercise allowed, forbidden, malformed, concurrent and dependency-failure cases. Prove the harness observes allowed effects. Assert the exact refusal and absence of forbidden disclosures, writes, sends and charges. In an isolated copy, remove each guard in turn and run its entire test file unfiltered. Confirm the intended failure and restore the original. Test each claimed property separately.

## Independent review and audit

- **Question or change.** Answer narrowly. Give changed entry points independent, read-only review against the trusted base. Compare known findings and report new risks, regressions or changed impact. Keep unresolved issues visible. No automatic audit, reports or CI.
- **Broad source review.** Record reviewed revision, scope, omissions and assumptions. Reuse prior coverage only where code, dependencies and trust assumptions still hold. Review cross-component behavior. Static evidence cannot establish runtime reproduction.
- **CI review.** Load rules and tooling from a trusted base or approved pin. Isolate untrusted changes from shell execution, network access, write permissions and deployment secrets. Publish sanitized results separately, only when authorized.
- **Mandatory audit.** Require a full independent audit before first production release, before releases changing authentication, payments, paid providers or the user-data lifecycle, after security incidents before closure, and at least quarterly while live.

Explicitly select the six-phase workflow. The approved kit baseline is [Cloudflare security-audit](https://github.com/cloudflare/security-audit-skill/tree/c1c8a8c1471069fb0e188eeaff69b8e8db6564a8). Require independent verification of retained findings and passing coverage and findings validators. A source review alone cannot satisfy this gate. Keep sensitive records outside the repository. Carry forward uncovered areas and recheck changed code. Execute target code only in an offline, resource-limited OS sandbox with disposable data, allowlisted environment, read-only source and toolchain, and scratch-only writes. Never audit against production.

If tooling, authorization or isolation is missing, report the limitation and leave the gate open. Identify unexamined surfaces and distinguish confirmed findings from hypotheses. Fix shared causes, prove regression coverage and seek approval for product changes. State what the evidence shows and what remains unknown. Absence of evidence cannot establish that no compromise occurred.

## References

[Cloudflare review modes](https://github.com/cloudflare/security-audit-skill/blob/main/skills/security-audit/SKILL.md) · [Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [Secrets](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) · [OWASP API limits](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/) · [SQL](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) · [Browser output](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) · [Uploads](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) · [Google Cloud keys](https://cloud.google.com/docs/authentication/api-keys-best-practices) · [GitHub CI](https://docs.github.com/en/actions/reference/security/secure-use) · [OpenAI agents](https://developers.openai.com/api/docs/guides/agent-builder-safety) · [Claude Code](https://code.claude.com/docs/en/security)
