# Security & Compliance at Scale — Practice

**Difficulty:** 🟡 Intermediate · **Mode:** Hands-on code · **Time:** ~60 min

## Scenario
Your org runs about 40 services. A recent security review found the same issues repeatedly: storage accounts with public network access, services authenticating with long-lived connection strings, and some endpoints still allowing TLS 1.0. A compliance audit next semester requires evidence that encryption in transit and identity-based access are enforced everywhere. Meanwhile, a team is designing a new "tenant webhook" feature that calls customer-provided URLs from your backend.

You want to (1) build a fail-closed guardrail that every deployment pipeline can run, and (2) lead the threat model for the webhook feature.

## Your task
- [ ] Open `starter.py` and implement `check_resource` so it returns every policy violation for a resource config, failing closed when fields are missing.
- [ ] Implement `apply_exceptions` so only unexpired, owned exceptions suppress a violation.
- [ ] Implement `stride_for` to return the STRIDE categories to examine for a DFD element, and make the self-checks pass (`python3 starter.py`).
- [ ] Write a short **threat model** for the tenant webhook feature (README answer): DFD elements and trust boundaries, at least five STRIDE threats with mitigations. Consider server-side request forgery.
- [ ] Write a 5-bullet **rollout plan** for the guardrail across 40 services (warn mode, exceptions, metrics, enforcement date).

## Hints
<details><summary>Hint 1</summary>"Fail closed" means a missing <code>minimumTlsVersion</code> or <code>publicNetworkAccess</code> field is treated as the insecure value.</details>
<details><summary>Hint 2</summary>Calling arbitrary customer URLs from inside your network is a classic SSRF risk: think about internal IP ranges, cloud metadata endpoints, redirects and DNS rebinding.</details>

## What good looks like
- All self-checks in `starter.py` pass, and missing fields produce violations.
- Exceptions require an owner and an expiry; expired exceptions do not suppress.
- The threat model marks trust boundaries and covers SSRF, spoofed webhook payloads (signing), secret handling for webhook credentials, DoS via slow endpoints, and audit logging.
- The rollout plan starts in audit/warn mode, publishes a metric, and has a dated switch to enforce.
- Mitigations become concrete work items, not general advice.

## When you're done
Run `/learn:practice Security & Compliance at Scale` in Claude Code and paste or point to your answer for feedback.
