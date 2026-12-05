// Idempotent jobs, cursor-based backfills and zero-downtime migration rules.
//
// Run: node starter.mjs   (no dependencies)
// Fill in the TODOs until every self-check prints OK.

/**
 * Run `effect()` at most once per idempotency key.
 *   claims: a Set of keys already claimed (stands in for a table with a unique index)
 * If the key is already claimed, return "duplicate" without calling effect.
 * Otherwise claim the key, call effect(), and return "done".
 * If effect() throws, release the claim (so a retry can try again) and rethrow.
 */
export function runOnce(claims, key, effect) {
  // TODO: implement
  throw new Error("NotImplementedError: runOnce");
}

/**
 * Cursor-based batching over ascending, unique ids.
 *   ids:       ascending array of numbers (the table's primary keys right now)
 *   cursor:    last processed id, or null to start from the beginning
 *   batchSize: max ids per batch
 * Return { batch, cursor } where batch = the next ids strictly greater than cursor,
 * and cursor = last id in the batch, or null if the batch is empty (done).
 */
export function nextBatch(ids, cursor, batchSize) {
  // TODO: implement
  throw new Error("NotImplementedError: nextBatch");
}

/**
 * Classify a schema operation as safe to run while old and new code are both deployed.
 * op shapes and rules:
 *   { type: "add_column", nullable: bool, hasDefault: bool }   safe if nullable OR hasDefault
 *   { type: "add_table" }                                      safe
 *   { type: "rename_column" }                                  never safe
 *   { type: "remove_column", ignoredInDeployedCode: bool }     safe only if ignoredInDeployedCode
 *   { type: "add_index", online: bool, largeTable: bool }      safe if !largeTable OR online
 * Unknown types are not safe. Return a boolean.
 */
export function isSafeMigration(op) {
  // TODO: implement
  throw new Error("NotImplementedError: isSafeMigration");
}

function check(name, cond) {
  console.log((cond ? "OK   " : "FAIL ") + name);
}

// runOnce
const claims = new Set();
let syncs = 0;
check("first run does the effect", runOnce(claims, "tag_change:42", () => { syncs++; }) === "done");
check("retry is a duplicate", runOnce(claims, "tag_change:42", () => { syncs++; }) === "duplicate");
check("effect ran exactly once", syncs === 1);
let threw = false;
try { runOnce(claims, "tag_change:43", () => { throw new Error("timeout"); }); } catch { threw = true; }
check("failure rethrows", threw);
check("failure releases claim so retry can run", runOnce(claims, "tag_change:43", () => { syncs++; }) === "done" && syncs === 2);

// nextBatch: simulate a backfill interrupted by a deploy, with rows inserted mid-way
let ids = [1, 2, 3, 5, 8, 13, 21, 34, 55, 89];
const seen = [];
let state = nextBatch(ids, null, 4);
seen.push(...state.batch);
check("first batch", JSON.stringify(state) === JSON.stringify({ batch: [1, 2, 3, 5], cursor: 5 }));
const persistedCursor = state.cursor; // "deploy" happens here; only the cursor survives
ids = [1, 2, 3, 4, 5, 8, 13, 21, 34, 55, 89, 144]; // 4 inserted behind the cursor, 144 ahead
state = { cursor: persistedCursor, batch: [] };
do {
  state = nextBatch(ids, state.cursor, 4);
  seen.push(...state.batch);
} while (state.cursor !== null);
check("no id processed twice", new Set(seen).size === seen.length);
check("new row ahead of cursor is included", seen.includes(144));
check("resumed after cursor (row 4 left to dual-write path)", !seen.includes(4));
check("empty batch ends with null cursor", JSON.stringify(nextBatch([1, 2], 2, 10)) === JSON.stringify({ batch: [], cursor: null }));

// isSafeMigration
check("nullable add_column is safe", isSafeMigration({ type: "add_column", nullable: true, hasDefault: false }) === true);
check("NOT NULL without default is unsafe", isSafeMigration({ type: "add_column", nullable: false, hasDefault: false }) === false);
check("rename is unsafe", isSafeMigration({ type: "rename_column" }) === false);
check("remove before ignoring is unsafe", isSafeMigration({ type: "remove_column", ignoredInDeployedCode: false }) === false);
check("remove after ignoring is safe", isSafeMigration({ type: "remove_column", ignoredInDeployedCode: true }) === true);
check("blocking index on large table is unsafe", isSafeMigration({ type: "add_index", online: false, largeTable: true }) === false);
check("online index on large table is safe", isSafeMigration({ type: "add_index", online: true, largeTable: true }) === true);
check("unknown op is unsafe", isSafeMigration({ type: "truncate_table" }) === false);
