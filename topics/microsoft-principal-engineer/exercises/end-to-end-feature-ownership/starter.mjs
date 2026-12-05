// End-to-End Feature Ownership: rollout bucketing and go/no-go gate.
// Run: node starter.mjs   (plain Node, no dependencies)
import { createHash } from "node:crypto";
import assert from "node:assert/strict";

/**
 * Flag config shape:
 * { name: string, enabled: boolean, percent: number (0-100), internalTenants: string[] }
 *
 * TODO: implement isEnabled(config, tenantId)
 *  - return false if config is missing, malformed, or enabled === false (fail safe)
 *  - return true for tenants listed in internalTenants (dogfood)
 *  - otherwise bucket = hash(config.name + ":" + tenantId) mod 100; on if bucket < percent
 *  - must be deterministic (same tenant + flag => same answer every call)
 */
export function bucketOf(flagName, tenantId) {
  const digest = createHash("sha256").update(`${flagName}:${tenantId}`).digest();
  return digest.readUInt32BE(0) % 100;
}

export function isEnabled(config, tenantId) {
  // TODO
  throw new Error("not implemented");
}

/**
 * TODO: implement evaluateGate(metrics, criteria)
 * metrics:  { failureRatePct, controlFailureRatePct, p99Ms, controlP99Ms, sev2PlusIcms, dependencyCallIncreasePct }
 * criteria: { maxFailureDeltaPct, maxP99RegressionPct, maxSev2PlusIcms, maxDependencyCallIncreasePct }
 * Return { go: boolean, reasons: string[] } where reasons lists every failed criterion.
 */
export function evaluateGate(metrics, criteria) {
  // TODO
  throw new Error("not implemented");
}

// ---------- self-checks ----------
const flag = { name: "portal.savedFilters.enabled", enabled: true, percent: 10, internalTenants: ["msft-internal-1"] };

assert.equal(isEnabled(null, "t1"), false, "missing config must fail safe");
assert.equal(isEnabled({ ...flag, enabled: false }, "msft-internal-1"), false, "global off wins");
assert.equal(isEnabled(flag, "msft-internal-1"), true, "internal tenants are always on when flag enabled");
assert.equal(isEnabled({ ...flag, percent: 0 }, "t1"), false);
assert.equal(isEnabled({ ...flag, percent: 100 }, "t1"), true);
for (let i = 0; i < 50; i++) assert.equal(isEnabled(flag, "tenant-42"), isEnabled(flag, "tenant-42"), "must be sticky");

let on = 0;
for (let i = 0; i < 10000; i++) if (isEnabled(flag, `tenant-${i}`)) on++;
assert.ok(on > 800 && on < 1200, `~10% expected, got ${on / 100}%`);

const criteria = { maxFailureDeltaPct: 0.1, maxP99RegressionPct: 10, maxSev2PlusIcms: 0, maxDependencyCallIncreasePct: 5 };
const healthy = { failureRatePct: 0.25, controlFailureRatePct: 0.2, p99Ms: 420, controlP99Ms: 400, sev2PlusIcms: 0, dependencyCallIncreasePct: 2 };
assert.deepEqual(evaluateGate(healthy, criteria), { go: true, reasons: [] });

const bad = { ...healthy, p99Ms: 480, dependencyCallIncreasePct: 9 };
const r = evaluateGate(bad, criteria);
assert.equal(r.go, false);
assert.equal(r.reasons.length, 2, "report every failed criterion, not just the first");

console.log("All checks passed.");
