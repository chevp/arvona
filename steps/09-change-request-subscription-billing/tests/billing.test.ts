import { test } from "node:test";
import assert from "node:assert/strict";
import { MONTHLY, YEARLY } from "../src/billing/domain/plan.ts";
import { anna, day, fakeCards } from "./helpers.ts";

test("REQ-1 two plans, each period charged on its first day", () => {
  const { run, charges } = fakeCards();
  run.subscribe(anna, MONTHLY, day("2026-03-01"));
  run.subscribe({ id: "S-2", name: "Ben" }, YEARLY, day("2026-03-01"));
  for (let d = day("2026-03-01"); d < day("2026-03-01") + 31; d++) run.run(d);
  assert.deepEqual(charges.map((c) => c.amount), [1_200, 12_000, 1_200]);
});

test("REQ-3 three dunning attempts after 1, 3 and 7 days, then pause", () => {
  const { run, charges } = fakeCards(() => true);
  const s = run.subscribe(anna, MONTHLY, day("2026-03-01"));
  const tried: number[] = [];
  for (let d = day("2026-03-01"); d < day("2026-03-01") + 20; d++) {
    const before = s.failedAttempts;
    run.run(d);
    if (s.failedAttempts > before) tried.push(d - day("2026-03-01"));
  }
  assert.deepEqual(tried, [0, 1, 3, 7]);
  assert.equal(s.status, "paused");
  assert.equal(charges.length, 0);
});

test("REQ-4 a cancellation ends the subscription at the end of the paid period", () => {
  const { run, charges } = fakeCards();
  const s = run.subscribe(anna, MONTHLY, day("2026-03-01"));
  run.run(day("2026-03-01"));
  s.cancel();
  for (let d = day("2026-03-02"); d < day("2026-03-01") + 90; d++) run.run(d);
  assert.equal(s.status, "cancelled");
  assert.equal(charges.length, 1);
});

test("INV-1 a billing period is charged at most once", () => {
  const { run, charges } = fakeCards();
  run.subscribe(anna, MONTHLY, day("2026-03-01"));
  for (let i = 0; i < 5; i++) run.run(day("2026-03-01"));
  assert.equal(charges.length, 1);
  const references = charges.map((c) => c.reference);
  assert.equal(new Set(references).size, references.length);
});

test("INV-3 a paused or cancelled subscription is never charged", () => {
  const { run, charges } = fakeCards((_ref, attempt) => attempt <= 4);
  const s = run.subscribe(anna, MONTHLY, day("2026-03-01"));
  for (let d = day("2026-03-01"); d < day("2026-03-01") + 200; d++) run.run(d);
  assert.equal(s.status, "paused");
  assert.equal(charges.length, 0);
});
