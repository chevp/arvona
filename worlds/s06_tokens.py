"""Step 06 - measured facts and tokens.

``measure`` writes what a world *is* into ``data/facts.json`` (checked in, so
it is evidence, not cache). A token in ``tokens/core.json`` is a value every
world and tool must agree on. A token is either *decided* (a person chose it,
with a reason) or *measured* (it points at the fact it came from). A measured
token whose written value differs from its source is drift - a finding, not a
typo.
"""

from __future__ import annotations

import json

from worlds import s01_world as w
from worlds import s03_graph as graph
from worlds.cli import command


def facts(world: w.World) -> dict:
    nodes = graph.read_nodes(world)
    by_kind: dict[str, int] = {}
    for node in nodes.values():
        by_kind[node["kind"]] = by_kind.get(node["kind"], 0) + 1
    health = [n["props"]["health"] for n in nodes.values() if n["kind"] == "plant" and "health" in n["props"]]
    return {
        "nodes": len(nodes),
        "kinds": dict(sorted(by_kind.items())),
        "plants": by_kind.get("plant", 0),
        "creatures": by_kind.get("creature", 0),
        "min_health": round(min(health), 3) if health else None,
        "avg_health": round(sum(health) / len(health), 3) if health else None,
    }


def measure(world: w.World) -> dict:
    data = facts(world)
    w.write_json(world.path / "data" / "facts.json", data)
    return data


def _dig(data, dotted: str):
    for key in dotted.split(".") if dotted else []:
        data = data[key]
    return data


def resolve_source(source: str, root=None):
    """``<world-id8>:<file>#<dotted.key>`` -> the value at that place."""
    ref, _, rest = source.partition(":")
    rel, _, key = rest.partition("#")
    world = w.load(ref, root)
    data = w.read_json(world.path / rel)
    if data is None:
        raise KeyError(f"{source}: file missing")
    return _dig(data, key)


def tokens(root=None) -> dict:
    root = root or w.find_root()
    return w.read_json(root / "tokens" / "core.json", {})


def token(name: str, default=None):
    tok = tokens().get(name)
    return tok["value"] if tok else default


def check_tokens(root=None) -> list[dict]:
    findings = []
    for name, tok in tokens(root).items():
        if "source" not in tok:
            if not tok.get("decided"):
                findings.append({"token": name, "problem": "neither measured (source) nor decided (reason)"})
            continue
        try:
            measured = resolve_source(tok["source"], root)
        except (KeyError, SystemExit) as err:
            findings.append({"token": name, "problem": f"source unreadable: {err}"})
            continue
        if measured != tok["value"]:
            findings.append({"token": name, "problem": "drift", "written": tok["value"], "measured": measured})
    return findings


@command("measure", "write a world's measured facts to data/facts.json", lambda p: p.add_argument("world"))
def cmd_measure(ns) -> int:
    world = w.load(ns.world)
    print(json.dumps(measure(world), indent=2))
    return 0


@command("tokens", "list tokens and check them for drift")
def cmd_tokens(ns) -> int:
    for name, tok in tokens().items():
        origin = tok.get("source") or f"decided: {tok.get('decided', '?')}"
        print(f"{name:24} {json.dumps(tok['value']):10} {origin}")
    findings = check_tokens()
    for f in findings:
        if f["problem"] == "drift":
            print(f"[drift] {f['token']}: written {json.dumps(f['written'])}, measured {json.dumps(f['measured'])}")
        else:
            print(f"[token] {f['token']}: {f['problem']}")
    return 1 if findings else 0
