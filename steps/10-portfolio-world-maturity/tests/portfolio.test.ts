import { test } from "node:test";
import assert from "node:assert/strict";
import { delegation } from "../src/portfolio/domain/delegation.ts";
import { report } from "../src/portfolio/application/report.ts";
import { worldsIn } from "../src/edge/worlds.ts";
import { page } from "../src/edge/page.ts";

const world = (folder: string, level: number, findings: string[] = []) =>
  ({ folder, stack: "TypeScript", level, levelName: "", findings, next: level < 5 ? ["something"] : [] });

test("REQ-1 one row per project with level and findings", () => {
  const r = report([world("b", 2), world("a", 4, ["glossary: x"])]);
  assert.deepEqual(r.rows.map((x) => [x.folder, x.level, x.findings.length]), [["a", 4, 1], ["b", 2, 0]]);
});

test("REQ-2 the delegation follows the policy of ADR-001", () => {
  assert.deepEqual([0, 1, 2, 3, 4, 5].map((l) => delegation(l, 0)), [
    "no agent", "agent pairs with a person", "agent with review", "agent with review", "agent alone", "agent alone",
  ]);
});

test("INV-1 a project with a finding is never delegated to an agent alone", () => {
  for (let level = 0; level <= 5; level++) assert.equal(delegation(level, 1), "fix the world first");
});

test("INV-2 every project exactly once", () => {
  const r = report([world("a", 1), world("a", 1), world("b", 3)]);
  assert.deepEqual(r.rows.map((x) => x.folder), ["a", "b"]);
});

test("REQ-3 the page is self-contained and escapes what it shows", () => {
  const html = page(report([world("<x>", 1)]), "t");
  assert.ok(html.startsWith("<!DOCTYPE html>"));
  assert.ok(!/https?:\/\//.test(html), "no link to the internet");
  assert.ok(html.includes("&lt;x&gt;") && !html.includes("<x>"));
});

test("CR-1 REQ-4 the next rung comes from world-check for every real step", () => {
  const worlds = worldsIn("..");
  assert.ok(worlds.length >= 10);
  for (const w of worlds) assert.equal(w.next.length === 0, w.level === 5, w.folder);
  assert.equal(worlds.find((w) => w.folder.startsWith("01-"))?.level, 1);
});
