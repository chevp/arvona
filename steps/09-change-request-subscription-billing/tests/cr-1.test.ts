// CR-1: upgrades take effect immediately, with proration.
import { test } from "node:test";
import assert from "node:assert/strict";
import { MONTHLY, YEARLY } from "../src/billing/domain/plan.ts";
import { credit, upgradeCharge } from "../src/billing/domain/proration.ts";
import { anna, day, fakeCards } from "./helpers.ts";

test("CR-1 REQ-2 an upgrade takes effect immediately and is charged the same day", () => {
  const { run, charges } = fakeCards();
  const s = run.subscribe(anna, MONTHLY, day("2026-03-01"));
  run.run(day("2026-03-01"));
  const owed = run.upgrade(s, day("2026-03-11")); // 10 of 30 days used
  assert.equal(owed, 12_000 - 800);
  assert.equal(s.plan.id, "yearly");
  assert.equal(s.periodStart, day("2026-03-11"));
  run.run(day("2026-03-11"));
  assert.deepEqual(charges.map((c) => c.amount), [1_200, 11_200]); // INV-1: not charged again that day
});

test("CR-1 REQ-5 proration by days, rounded up in favour of the subscriber", () => {
  assert.equal(credit(MONTHLY, 0, 10), 800);
  assert.equal(credit(MONTHLY, 0, 7), 920); // 1200 * 23 / 30 = 920
  assert.equal(credit(MONTHLY, 0, 1), 1_160);
  assert.equal(credit({ ...MONTHLY, priceRappen: 1_000 }, 0, 1), 967); // 966.67 -> 967
});

test("CR-1 INV-2 an upgrade never costs more than the new plan", () => {
  for (let used = 0; used <= 40; used++) {
    const owed = upgradeCharge(MONTHLY, YEARLY, 0, used);
    assert.ok(owed <= YEARLY.priceRappen && owed >= 0, `day ${used}: ${owed}`);
  }
});
