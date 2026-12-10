// The report: every project exactly once (INV-2), in folder order.
import { type Row, type World, row } from "../domain/row.ts";
import { type Delegation } from "../domain/delegation.ts";

export type Report = { rows: Row[]; summary: Record<string, number> };

export function report(worlds: World[]): Report {
  const seen = new Set<string>();
  const rows: Row[] = [];
  for (const world of [...worlds].sort((a, b) => a.folder.localeCompare(b.folder))) {
    if (seen.has(world.folder)) continue; // INV-2
    seen.add(world.folder);
    rows.push(row(world));
  }
  const summary: Record<string, number> = {};
  for (const r of rows) summary[r.delegation] = (summary[r.delegation] ?? 0) + 1;
  return { rows, summary };
}

export function table(r: Report): string {
  const lines = ["level  findings  delegation                  project"];
  for (const x of r.rows) {
    lines.push(`L${x.level}     ${String(x.findings.length).padEnd(9)} ${x.delegation.padEnd(27)} ${x.folder}`);
    if (x.next.length) lines.push(`                 next: ${x.next.join("; ")}`);
  }
  const counts = Object.entries(r.summary).map(([d, n]) => `${n} ${d as Delegation}`);
  return [...lines, "", counts.join(", ")].join("\n");
}
