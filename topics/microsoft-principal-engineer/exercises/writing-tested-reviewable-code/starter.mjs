// Writing Tested, Reviewable Code -- starter
//
// Run:  node starter.mjs
// No dependencies. A teammate's token-bucket limiter is about to be wired into
// the request pipeline. It has ONE existing test. Your job: write the tests a
// careful reviewer would ask for, find the bug(s) they expose, and fix them.

import assert from 'node:assert/strict';

// ---------------------------------------------------------------------------
// Code under test
// ---------------------------------------------------------------------------

export class FakeClock {
  constructor(ms = 0) { this.ms = ms; }
  now() { return this.ms; }
  advance(ms) { this.ms += ms; }
}

export class TokenBucketLimiter {
  /**
   * @param {number} capacity          max tokens per tenant
   * @param {number} refillPerSecond   tokens added per second
   * @param {{now(): number}} clock    injected so tests never sleep
   */
  constructor(capacity, refillPerSecond, clock) {
    this.capacity = capacity;
    this.refillPerSecond = refillPerSecond;
    this.clock = clock;
    this.buckets = new Map(); // tenant -> { tokens, last }
  }

  tryAcquire(tenant) {
    const now = this.clock.now();
    let b = this.buckets.get(tenant);
    if (!b) {
      b = { tokens: this.capacity, last: now };
      this.buckets.set(tenant, b);
    }
    const elapsedSec = (now - b.last) / 1000;
    b.tokens = b.tokens + elapsedSec * this.refillPerSecond;
    b.last = now;
    if (b.tokens > 0) {
      b.tokens -= 1;
      return true;
    }
    return false;
  }
}

// ---------------------------------------------------------------------------
// Tests (tiny runner, no framework)
// ---------------------------------------------------------------------------

const tests = [];
const test = (name, fn) => tests.push({ name, fn });
const todo = () => { throw Object.assign(new Error('TODO'), { todo: true }); };

// Existing test (passes today)
test('TryAcquire_WithinCapacity_Allows', () => {
  const limiter = new TokenBucketLimiter(2, 1, new FakeClock());
  assert.equal(limiter.tryAcquire('a'), true);
  assert.equal(limiter.tryAcquire('a'), true);
});

// TODO 1: name and write each test below (Arrange / Act / Assert, one behaviour each).
test('TryAcquire_WhenBucketEmpty_Denies', () => {
  todo();
});

test('TryAcquire_AfterRefillInterval_AllowsAgain', () => {
  todo();
});

test('TryAcquire_AfterLongIdle_NeverExceedsCapacity', () => {
  // e.g. capacity 2, idle for 1 hour, then 3 rapid calls: the 3rd must be denied.
  todo();
});

test('TryAcquire_PartialRefill_DoesNotGrantFractionalToken', () => {
  // e.g. capacity 1, refill 1/sec: empty the bucket, advance 500 ms -> denied.
  todo();
});

test('TryAcquire_TenantsAreIsolated', () => {
  todo();
});

// TODO 2: when your tests expose bugs, fix TokenBucketLimiter above (keep the fix minimal).
// TODO 3: in NOTES below, write the PR description you would send with this change.
export const NOTES = `
What / why:
Testing:
Risk & rollout:
`;

let failed = 0;
for (const { name, fn } of tests) {
  try {
    fn();
    console.log(`PASS  ${name}`);
  } catch (e) {
    if (e.todo) console.log(`TODO  ${name}`);
    else { failed++; console.log(`FAIL  ${name}: ${e.message.split('\n')[0]}`); }
  }
}
process.exitCode = failed ? 1 : 0;
