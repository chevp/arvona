// REQ-3: one HTML page, no server, no internet.
import type { Report } from "../portfolio/application/report.ts";
import { EXPLAINED } from "../portfolio/domain/delegation.ts";

const esc = (s: string) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

export function page(r: Report, title: string): string {
  const rows = r.rows.map((x) => `
    <tr>
      <td>${esc(x.folder)}</td><td>${esc(x.stack)}</td>
      <td class="lv"><b>L${x.level}</b> ${esc(x.levelName)}</td>
      <td class="${x.findings.length ? "red" : "green"}">${x.findings.length ? `${x.findings.length}<ul>${x.findings.map((f) => `<li>${esc(f)}</li>`).join("")}</ul>` : "none"}</td>
      <td><b>${esc(x.delegation)}</b><br><small>${esc(EXPLAINED[x.delegation])}</small></td>
      <td>${x.next.length ? `<ul>${x.next.map((n) => `<li>${esc(n)}</li>`).join("")}</ul>` : "<small>top level</small>"}</td>
    </tr>`).join("");
  return `<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>${esc(title)}</title>
<style>
  body { font: 15px/1.45 system-ui, sans-serif; margin: 2rem; color: #1d1d1f; }
  table { border-collapse: collapse; width: 100%; }
  th, td { text-align: left; vertical-align: top; padding: .55rem .7rem; border-bottom: 1px solid #ddd; }
  th { font-size: 13px; color: #555; }
  ul { margin: .2rem 0 0; padding-left: 1.1rem; } small { color: #666; }
  .red { color: #b3261e; } .green { color: #1b6e3a; } .lv { white-space: nowrap; }
</style></head><body>
<h1>${esc(title)}</h1>
<p>${Object.entries(r.summary).map(([d, n]) => `${n} × <b>${esc(d)}</b>`).join(" · ")}</p>
<table><thead><tr><th>Project</th><th>Stack</th><th>Maturity</th><th>Findings</th><th>Delegation</th><th>Next rung</th></tr></thead>
<tbody>${rows}</tbody></table>
</body></html>
`;
}
