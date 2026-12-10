// ADR-002: the only place that reads worlds, and only through world-check.
import { portfolio } from "../../../../tools/world-check.mjs";
import type { World } from "../portfolio/domain/row.ts";

export function worldsIn(dir: string, runTests = false): World[] {
  return portfolio(dir, { tests: runTests }).map((p: any) => ({
    folder: p.folder,
    stack: p.world.project.stack ?? "?",
    level: p.maturity.level,
    levelName: p.maturity.name,
    findings: p.results.filter((r: any) => !r.ok).flatMap((r: any) => r.problems.length ? r.problems.map((x: string) => `${r.name}: ${x}`) : [r.name]),
    next: p.maturity.next,
  }));
}
