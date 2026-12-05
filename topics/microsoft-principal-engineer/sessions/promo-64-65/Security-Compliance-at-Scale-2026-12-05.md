# Security & Compliance at Scale — Learning Session

> **Date:** 2026-12-05
> **Topic:** Microsoft Principal Engineer
> **Path:** 64 → 65: Principal SDE, Setting Direction → Security & Compliance at Scale
> **Level:** intermediate

---

## Positioning
Microsoft has made security its top engineering priority (the Secure Future Initiative), and security is typically an explicit expectation for engineers. At 65 you are expected to go beyond fixing findings: make the secure path the default for many teams, and lead threat modeling for systems whose failure would be a company-level event.

## Core Mechanism

### Threat modeling
Threat modeling is structured thinking about what can go wrong, done during design, when changes are cheap. A common four-question frame:
1. **What are we building?** Draw a data-flow diagram (DFD): external entities, processes, data stores, data flows, and **trust boundaries** (where data crosses between privilege levels, tenants, networks or organizations).
2. **What can go wrong?** Walk each element and flow with **STRIDE**:
   - **S**poofing (identity) → authentication
   - **T**ampering (data/code) → integrity
   - **R**epudiation → audit logging, non-repudiation
   - **I**nformation disclosure → confidentiality, encryption, access control
   - **D**enial of service → availability, quotas, throttling
   - **E**levation of privilege → authorization, least privilege
   Most serious threats sit on trust-boundary crossings.
3. **What are we going to do about it?** Mitigate, eliminate (remove the feature or data), transfer, or accept with an explicit owner and justification. Mitigations become work items, with tests where possible.
4. **Did we do a good job?** Validate: review with a security champion or security architect, pen testing or red team for high-risk systems, and update the model when the design changes.

Microsoft's Security Development Lifecycle (SDL) expects threat models for significant designs; the Microsoft Threat Modeling Tool is one common way to draw DFDs and generate STRIDE threats. At principal level you also look for **systemic** threats across services: shared credentials, overly broad service principals, cross-tenant data paths, build and supply-chain compromise, and lateral movement from a compromised low-value service.

### Secure-by-default platforms
Individual vigilance does not scale to thousands of engineers. Principals reduce risk by changing the platform so the secure choice is the easy choice:
- **Identity over secrets.** Use managed identities and short-lived tokens; eliminate long-lived keys and connection strings. Where secrets remain, keep them in a vault with automatic rotation.
- **Least privilege by default.** Scoped role assignments; just-in-time elevated access for production; no standing admin.
- **Encryption everywhere.** TLS 1.2+ in transit, encryption at rest on by default, customer-managed keys where required.
- **Network isolation.** Private endpoints, no public network access unless justified.
- **Golden paths**: service templates and shared libraries with auth, logging, input validation and dependency pinning built in.
- **Guardrails in the pipeline**: policy as code (e.g. Azure Policy, pipeline checks) that blocks or flags insecure configuration, secret scanning, dependency and container scanning, signed builds and SBOMs for supply-chain integrity.
- **Paved road plus exceptions.** Teams can deviate, but exceptions are explicit, time-bound, owned and visible.
- **Telemetry and audit.** Security-relevant logs retained and queryable for detection and investigation.

### Compliance at scale
Compliance regimes (e.g. SOC 2, ISO 27001, FedRAMP, GDPR data residency) turn into concrete controls: access reviews, change management, encryption, logging retention, data location. Scale it by **mapping controls to automated checks** and generating evidence continuously from the platform instead of manual audit spreadsheets. If a control is enforced by the platform, every team inherits compliance rather than re-proving it.

### Prioritizing
Rank by exposure and blast radius: internet-facing and cross-tenant paths, credentials with broad scope, and anything touching identity or the build system first. Track a few org-level metrics (e.g. percentage of services with no long-lived secrets, mean time to remediate critical vulnerabilities) rather than raw finding counts.

## Analogy
Secure-by-default platforms are like building codes plus pre-certified components: an electrician using a certified breaker panel inherits safety, and inspectors check the installation rather than re-deriving electrical theory.

What it does not cover: buildings face random failures and slow-moving hazards. Software faces adaptive attackers who look for the one exception, so you also need threat modeling, detection and response.

## Worked Example
A team adds an export feature: tenants can export reports to their own storage account. A slice of the threat model:

| Element / flow | STRIDE | Threat | Mitigation |
|---|---|---|---|
| Export worker → tenant storage (crosses tenant boundary) | I | Worker writes tenant A's data to tenant B's account | Destination validated against tenant's registered resource; per-tenant scoped token |
| Export API | S | Caller forges tenant ID | Tenant ID from validated token claims only, never request body |
| Export worker identity | E | Worker identity has write access to all tenants' storage | Per-request delegated access; no broad role |
| Export job store | R | Tenant disputes an export happened | Audit log with caller, destination, hash; retained per policy |

A platform-level guardrail that catches one recurring finding across all teams:
```python
# Pipeline check: fail the deployment if a storage resource allows public access
# or uses shared keys instead of identity-based auth.
def check_storage(resource: dict) -> list[str]:
    issues = []
    if resource.get("publicNetworkAccess", "Enabled") != "Disabled":
        issues.append("public network access must be disabled")
    if resource.get("allowSharedKeyAccess", True):
        issues.append("shared key access must be disabled; use managed identity")
    if resource.get("minimumTlsVersion", "TLS1_0") not in ("TLS1_2", "TLS1_3"):
        issues.append("minimum TLS must be 1.2+")
    return issues
```
Note the defaults: missing fields are treated as insecure, so the check fails closed.

## Common Misconceptions
- **"Threat modeling is a one-time compliance document."** It is a design tool and must be updated when the design changes.
- **"Security is the security team's job."** Security teams set policy and assist; engineering owns the design and the platform defaults.
- **"More scanners mean more security."** Without prioritization and secure defaults, scanners produce noise teams learn to ignore.
- **"Compliance equals security."** Compliance is a minimum bar of audited controls; a compliant system can still be breached.
- **"Secure-by-default means no exceptions."** It means exceptions are explicit, time-bound, owned and visible.

## Socratic Check
1. Why do most high-severity threats show up on trust-boundary crossings in a DFD?
<details><summary>Answer</summary>
Because that is where data or requests move between different privilege levels or owners: identity must be verified, input can be attacker-controlled, and authorization decisions are made. Within a boundary, components share trust; across one, every assumption must be checked.
</details>

2. Thirty teams each have a finding "storage account uses shared keys". What does a principal do differently from filing thirty bugs?
<details><summary>Answer</summary>
Fix the system: make identity-based access the template default, provide a migration library or tool, add a pipeline/policy guardrail that blocks new shared-key resources (fail closed), set a time-bound exception process for legacy cases, and track one org metric to drive the remaining migrations.
</details>

---

## Quick Summary
- Threat model during design: DFD with trust boundaries, STRIDE per element, mitigate or explicitly accept, validate.
- Look for systemic threats: broad identities, cross-tenant paths, supply chain.
- Make the secure path the default: identity over secrets, least privilege, encryption, private networking, guardrails in the pipeline.
- Scale compliance by mapping controls to automated checks and continuous evidence.
- Prioritize by exposure and blast radius; measure outcomes, not finding counts.

## Next Steps
- Practise: `/learn:practice Security & Compliance at Scale`
- Quiz: `/learn:quiz Security & Compliance at Scale`
