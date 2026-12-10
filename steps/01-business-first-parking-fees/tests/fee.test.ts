import { test } from "node:test";
import assert from "node:assert/strict";
import { feeInRappen, formatChf } from "../src/fee.ts";

const at = (minutes: number) => ({
  kind: "valid" as const,
  entry: new Date("2026-05-04T08:00:00Z"),
  exit: new Date(Date.parse("2026-05-04T08:00:00Z") + minutes * 60_000),
});

test("REQ-1 the first 30 minutes are free", () => {
  assert.equal(feeInRappen(at(0)), 0);
  assert.equal(feeInRappen(at(30)), 0);
});

test("REQ-2 every started hour costs CHF 2.50", () => {
  assert.equal(feeInRappen(at(31)), 250);
  assert.equal(feeInRappen(at(60)), 250);
  assert.equal(feeInRappen(at(61)), 500);
});

test("REQ-3 a day costs at most CHF 18.00", () => {
  assert.equal(feeInRappen(at(10 * 60)), 1800);
  assert.equal(feeInRappen(at(24 * 60)), 1800);
  assert.equal(feeInRappen(at(24 * 60 + 61)), 1800 + 500);
});

test("REQ-4 a lost ticket costs CHF 30.00", () => {
  assert.equal(feeInRappen({ kind: "lost" }), 3000);
  assert.equal(formatChf(3000), "CHF 30.00");
});
