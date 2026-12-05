// Testing Strategy & Quality: quota check + unit tests.
// Run: node starter.mjs   (plain Node, no dependencies)
import assert from "node:assert/strict";

export class QuotaExceededError extends Error {}
export class QuotaUnavailableError extends Error {}

/**
 * Decide whether `tenantId` may create `requested` more resources.
 * quotaClient.getUsage(tenantId) resolves to { usage: number | null | undefined, limit: number }
 * and may reject (e.g. { status: 429 } or { status: 503 }).
 *
 * TODO: implement.
 *  - null/undefined usage means a new tenant: treat as 0
 *  - allow when usage + requested <= limit; otherwise throw QuotaExceededError
 *  - reject non-numeric or negative usage/limit by throwing QuotaUnavailableError
 *  - if the dependency fails, throw QuotaUnavailableError (fail closed; caller maps to 503)
 */
export async function checkQuota(quotaClient, tenantId, requested = 1) {
  throw new Error("not implemented");
}

// ---------- tiny test harness ----------
const tests = [];
const test = (name, fn) => tests.push({ name, fn });
const fakeClient = (resp) => ({ getUsage: async () => (resp instanceof Error || resp?.status ? Promise.reject(resp) : resp) });

test("allows when under limit", async () => {
  await checkQuota(fakeClient({ usage: 3, limit: 10 }), "t1");
});

test("rejects when over limit", async () => {
  await assert.rejects(checkQuota(fakeClient({ usage: 10, limit: 10 }), "t1"), QuotaExceededError);
});

// TODO: boundary - usage 9, limit 10, requested 1 must be allowed
// TODO: regression for the escaped bug - usage null, limit 10 must be allowed
// TODO: usage undefined (field missing) must be allowed
// TODO: usage as a string "5" must throw QuotaUnavailableError (unexpected shape)
// TODO: dependency rejects with { status: 503 } -> QuotaUnavailableError
// TODO: requested 5 with usage 6, limit 10 -> QuotaExceededError

let failed = 0;
for (const t of tests) {
  try { await t.fn(); console.log("PASS", t.name); }
  catch (e) { failed++; console.log("FAIL", t.name, "-", e.message); }
}
assert.ok(tests.length >= 8, `write the TODO tests: ${tests.length}/8 present`);
assert.equal(failed, 0, `${failed} test(s) failed`);
console.log("All checks passed.");
