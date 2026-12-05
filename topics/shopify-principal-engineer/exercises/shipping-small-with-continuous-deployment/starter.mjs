// Feature-flag bucketing and staged-rollout decisions.
//
// Run: node starter.mjs   (no dependencies)
// Fill in the TODOs until every self-check prints OK.

/**
 * Return a stable bucket 0..99 for (flagName, actorId).
 * Hash the string `${flagName}:${actorId}` with a stable 32-bit string hash
 * (FNV-1a is suggested: offset 2166136261, prime 16777619, use Math.imul and >>> 0),
 * then take the result modulo 100.
 */
export function bucket(flagName, actorId) {
  // TODO: implement
  throw new Error("NotImplementedError: bucket");
}

/** Enabled when the actor's bucket is below the rollout percentage (0..100). */
export function isEnabled(flagName, actorId, percentage) {
  // TODO: implement
  throw new Error("NotImplementedError: isEnabled");
}

/**
 * Decide the next rollout step.
 *   stages:   ascending percentages, e.g. [1, 10, 50, 100]
 *   current:  index into stages of the current percentage
 *   metrics:  { errorRate, baselineErrorRate, p99Ms, baselineP99Ms, minutesAtStage }
 *   minDwell: minutes required at a stage before promoting
 *
 * Rules, in order:
 *   1. Rollback if errorRate > 1.5 * baselineErrorRate OR p99Ms > 1.2 * baselineP99Ms
 *      -> { action: "rollback", percentage: 0 }
 *   2. Hold if minutesAtStage < minDwell -> { action: "hold", percentage: stages[current] }
 *   3. Done if already at the last stage  -> { action: "done", percentage: stages[current] }
 *   4. Otherwise promote                   -> { action: "promote", percentage: stages[current + 1] }
 */
export function nextStep(stages, current, metrics, minDwell) {
  // TODO: implement
  throw new Error("NotImplementedError: nextStep");
}

function check(name, cond) {
  console.log((cond ? "OK   " : "FAIL ") + name);
}

const shops = Array.from({ length: 10000 }, (_, i) => `shop-${i + 1}`);

check("bucket is deterministic", bucket("delivery_estimate", "shop-42") === bucket("delivery_estimate", "shop-42"));
check("bucket in 0..99", shops.every((s) => { const b = bucket("delivery_estimate", s); return Number.isInteger(b) && b >= 0 && b < 100; }));

const deciles = new Array(10).fill(0);
for (const s of shops) deciles[Math.floor(bucket("delivery_estimate", s) / 10)]++;
check("roughly uniform (each decile 850..1150)", deciles.every((n) => n >= 850 && n <= 1150));

const at10 = shops.filter((s) => isEnabled("delivery_estimate", s, 10));
check("about 10% enabled", at10.length > 850 && at10.length < 1150);
check("monotonic: everyone at 10% is still on at 25%", at10.every((s) => isEnabled("delivery_estimate", s, 25)));
check("0% enables nobody", shops.every((s) => !isEnabled("delivery_estimate", s, 0)));
check("100% enables everybody", shops.every((s) => isEnabled("delivery_estimate", s, 100)));

const healthy = { errorRate: 0.002, baselineErrorRate: 0.002, p99Ms: 410, baselineP99Ms: 400, minutesAtStage: 120 };
const stages = [1, 10, 50, 100];
check("promote when healthy", JSON.stringify(nextStep(stages, 1, healthy, 60)) === JSON.stringify({ action: "promote", percentage: 50 }));
check("hold before dwell time", nextStep(stages, 1, { ...healthy, minutesAtStage: 20 }, 60).action === "hold");
check("rollback on errors", JSON.stringify(nextStep(stages, 2, { ...healthy, errorRate: 0.004 }, 60)) === JSON.stringify({ action: "rollback", percentage: 0 }));
check("rollback on latency even during dwell", nextStep(stages, 0, { ...healthy, p99Ms: 500, minutesAtStage: 5 }, 60).action === "rollback");
check("done at last stage", nextStep(stages, 3, healthy, 60).action === "done");
