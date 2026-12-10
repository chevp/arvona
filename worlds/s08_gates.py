"""Step 08 - quality gates as data.

A finding that must not come back becomes a gate in ``gates/gates.json``.
One runner checks them all and writes ``gates/results/latest.json``. Gates
read what is already on disk (facts, tokens, the last build); they never
re-run the expensive work themselves, so checking stays cheap enough to do
after every step an agent takes.
"""

from __future__ import annotations

import operator
import time

from worlds import s01_world as w
from worlds import s03_graph as graph
from worlds import s06_tokens as tok
from worlds import s07_kits as kits
from worlds.cli import command

OPS = {">=": operator.ge, "<=": operator.le, ">": operator.gt, "<": operator.lt, "==": operator.eq}


def gates(root=None) -> list[dict]:
    root = root or w.find_root()
    return w.read_json(root / "gates" / "gates.json", [])


def record_build(world: w.World, result: dict) -> None:
    """After-build hook: keep the outcome of the last build for the gates."""
    w.write_json(world.gen / "last_build.json", {
        "at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "built": len(result["built"]),
        "conflicts": len(result.get("conflicts", [])),
    })


graph.AFTER_BUILD.append(record_build)


def _applies(gate: dict, world: w.World) -> bool:
    scope = gate.get("worlds", "*")
    return scope == "*" or world.id in (scope if isinstance(scope, list) else [scope])


def check(gate: dict, world: w.World | None) -> tuple[str, str]:
    """Return ``(status, detail)`` with status pass, fail or skip."""
    kind, spec = gate["kind"], gate.get("check", {})
    if kind == "contract":
        path = world.path / spec["exists"]
        return ("pass", spec["exists"]) if path.exists() else ("fail", f"missing {spec['exists']}")
    if kind == "measured":
        facts = w.read_json(world.path / "data" / "facts.json")
        if facts is None:
            return "skip", "no data/facts.json (run measure)"
        value = facts.get(spec["fact"])
        limit = tok.token(spec["token"]) if "token" in spec else spec["value"]
        if value is None:
            return "skip", f"no fact '{spec['fact']}'"
        ok = OPS[spec["op"]](value, limit)
        origin = f" (token {spec['token']})" if "token" in spec else ""
        return ("pass" if ok else "fail"), f"{spec['fact']} = {value}, needs {spec['op']} {limit}{origin}"
    if kind == "conflict":
        last = w.read_json(world.gen / "last_build.json")
        if last is None:
            return "skip", "not built yet"
        n = last["conflicts"]
        return ("pass" if n == 0 else "fail"), f"{n} conflicts in the last build"
    if kind == "tokens":
        findings = tok.check_tokens()
        return ("pass", "no drift") if not findings else ("fail", f"{len(findings)} token findings")
    if kind == "kits":
        found = kits.forks()
        return ("pass", "no forks") if not found else ("fail", "; ".join(found))
    return "fail", f"unknown gate kind '{kind}'"


def run(world_ref: str | None = None, root=None) -> list[dict]:
    root = root or w.find_root()
    worlds = [w.load(world_ref, root)] if world_ref else w.list_worlds(root)
    results = []
    for gate in gates(root):
        if gate["kind"] in ("tokens", "kits"):
            status, detail = check(gate, None)
            results.append({"gate": gate["id"], "world": "*", "status": status, "detail": detail})
            continue
        for world in worlds:
            if _applies(gate, world):
                status, detail = check(gate, world)
                results.append({"gate": gate["id"], "world": world.id, "status": status, "detail": detail})
    w.write_json(root / "gates" / "results" / "latest.json", {
        "at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "results": results,
    })
    return results


def latest(root=None) -> list[dict]:
    root = root or w.find_root()
    return (w.read_json(root / "gates" / "results" / "latest.json", {}) or {}).get("results", [])


@command("gate", "run the quality gates", lambda p: p.add_argument("world", nargs="?"))
def cmd_gate(ns) -> int:
    titles = {g["id"]: g["title"] for g in gates()}
    results = run(ns.world)
    for r in results:
        print(f"{r['status'].upper():4} {r['gate']:4} {r['world']:9} {titles[r['gate']]}: {r['detail']}")
    failed = [r for r in results if r["status"] == "fail"]
    print(f"{len(results) - len(failed)} of {len(results)} not failing")
    return 1 if failed else 0
