"""Step 12 - the hub: every world on one page.

``hub`` writes ``gen/hub.html`` at the playground root: one card per world
with its map, maturity level, gates, facts and the last entries of its
agent's journal, plus the shared tokens and kits. It is generated from the
same files the agent reads, so a person and the agent look at the same truth.
"""

from __future__ import annotations

import html
import json

from worlds import s01_world as w
from worlds import s06_tokens as tok
from worlds import s07_kits as kits
from worlds import s08_gates as gates
from worlds import s09_maturity as maturity
from worlds.cli import command

CSS = """
body{font-family:system-ui,sans-serif;margin:0;background:#f6f6f2;color:#222}
header{padding:20px 28px;background:#2f4f3a;color:#fff}
header h1{margin:0;font-size:22px} header p{margin:4px 0 0;opacity:.8}
main{padding:20px 28px;display:grid;gap:20px}
.card{background:#fff;border:1px solid #ddd;border-radius:8px;padding:16px 20px}
.card h2{margin:0 0 4px;font-size:18px} .muted{color:#777;font-size:13px}
.row{display:grid;grid-template-columns:440px 1fr;gap:24px;align-items:start}
h3{font-size:14px;margin:12px 0 4px}
.map svg{width:100%;height:auto;border:1px solid #ddd;border-radius:4px}
.level{display:inline-block;padding:2px 8px;border-radius:10px;background:#2f4f3a;color:#fff;font-size:12px}
table{border-collapse:collapse;font-size:13px} td,th{padding:3px 8px;text-align:left;border-bottom:1px solid #eee}
.pass{color:#2e7d32}.fail{color:#c62828;font-weight:600}.skip{color:#999}
ul{margin:4px 0;padding-left:18px;font-size:13px}
"""


def _esc(value) -> str:
    return html.escape(str(value))


def world_card(world: w.World) -> str:
    lvl, missing = maturity.level(world)
    name = maturity.LEVELS[lvl] if lvl >= 0 else "-"
    map_file = world.gen / "map.svg"
    svg = map_file.read_text(encoding="utf-8") if map_file.is_file() else "<p class='muted'>not built yet</p>"
    results = [r for r in gates.latest() if r["world"] == world.id]
    gate_rows = "".join(
        f"<tr><td>{_esc(r['gate'])}</td><td class='{r['status']}'>{r['status']}</td><td>{_esc(r['detail'])}</td></tr>"
        for r in results
    ) or "<tr><td class='muted'>no gate run yet</td></tr>"
    facts = w.read_json(world.path / "data" / "facts.json", {}) or {}
    fact_rows = "".join(f"<tr><td>{_esc(k)}</td><td>{_esc(json.dumps(v))}</td></tr>" for k, v in facts.items())
    journal_file = world.gen / "journal.jsonl"
    entries = journal_file.read_text(encoding="utf-8").splitlines()[-6:] if journal_file.is_file() else []
    journal = "".join(
        f"<li><b>{_esc(e['action'])}</b> {_esc(e['outcome'] if e['outcome'] != e['action'] else '')} <span class='muted'>- {_esc(e['reason'])}</span></li>"
        for e in map(json.loads, entries)
    ) or "<li class='muted'>the agent has not run here yet</li>"
    todo = f"<p class='muted'>for L{lvl + 1}: {_esc('; '.join(missing))}</p>" if missing else ""
    return f"""
<section class="card">
  <h2>{_esc(world.name)} <span class="level">L{max(lvl, 0)} {_esc(name)}</span></h2>
  <div class="muted">{_esc(world.id)} - {_esc(world.path.name)}</div>{todo}
  <div class="row">
    <div class="map">{svg}</div>
    <div>
      <h3>Gates</h3><table>{gate_rows}</table>
      <h3>Facts</h3><table>{fact_rows}</table>
      <h3>Agent journal</h3><ul>{journal}</ul>
    </div>
  </div>
</section>"""


def shared_card() -> str:
    token_rows = "".join(
        f"<tr><td>{_esc(n)}</td><td>{_esc(json.dumps(t['value']))}</td>"
        f"<td class='muted'>{_esc(t.get('source') or 'decided: ' + t.get('decided', ''))}</td></tr>"
        for n, t in tok.tokens().items()
    )
    used = kits.usage()
    kit_rows = "".join(
        f"<tr><td>{_esc(n)}</td><td>{_esc(k['layer'])}</td><td>{_esc(k['status'])}</td>"
        f"<td>{len(used.get(n, []))} nodes</td></tr>"
        for n, k in kits.registry().items()
    )
    findings = tok.check_tokens()
    forks = kits.forks()
    notes = "".join(f"<li class='fail'>{_esc(f)}</li>" for f in [*map(json.dumps, findings), *forks])
    return f"""
<section class="card">
  <h2>Shared</h2>
  <div class="row">
    <div><h3>Tokens</h3><table>{token_rows}</table></div>
    <div><h3>Kits</h3><table>{kit_rows}</table></div>
  </div>
  <ul>{notes}</ul>
</section>"""


def write_hub(root=None) -> str:
    root = root or w.find_root()
    cards = "".join(world_card(world) for world in w.list_worlds(root))
    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Arvona hub</title><style>{CSS}</style></head>
<body><header><h1>Arvona hub</h1><p>Every world of the playground, from the files the agent reads.</p></header>
<main>{cards}{shared_card()}</main></body></html>
"""
    out = root / "gen" / "hub.html"
    w.write_text(out, page)
    return str(out)


@command("hub", "write gen/hub.html: every world on one page")
def cmd_hub(ns) -> int:
    print(f"wrote {write_hub()}")
    return 0
