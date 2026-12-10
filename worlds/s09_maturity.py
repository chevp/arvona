"""Step 09 - the maturity ladder.

Every world gets a level L0..L5, computed only from what is on disk. The rungs
are cumulative: the first missing rung stops the climb, and the scan says
exactly what is missing. So "how far along is this world?" has one answer
that a person and an agent read the same way.
"""

from __future__ import annotations

import json

from worlds import s01_world as w
from worlds import s03_graph as graph
from worlds import s08_gates as gates
from worlds.cli import command

LEVELS = ["ad hoc", "documented", "reusable", "systematic", "governed", "generative"]


def _named_somewhere(world: w.World, root) -> bool:
    """Findable: a token or a gate refers to the world by its id."""
    text = json.dumps(w.read_json(root / "tokens" / "core.json", {})) + json.dumps(gates.gates(root))
    return world.id in text


def rungs(world: w.World, root=None) -> list[tuple[int, str, bool]]:
    """``(level, requirement, met)`` for every requirement of every rung."""
    root = root or w.find_root()
    nodes = graph.read_nodes(world)
    results = [r for r in gates.latest(root) if r["world"] == world.id]
    return [
        (0, "a folder with world.json", (world.path / "world.json").is_file()),
        (1, "README.md", (world.path / "README.md").is_file()),
        (1, "something to look at (gen/map.svg, run build)", (world.gen / "map.svg").is_file()),
        (2, "uses a registered kit", any(n.get("kit") for n in nodes.values())),
        (3, "a stable id in world.json", "id" in world.descriptor),
        (3, "measured facts (data/facts.json)", (world.path / "data" / "facts.json").is_file()),
        (3, "findable: a token or a gate names its id", _named_somewhere(world, root)),
        (4, "an ownership contract (ownership.json)", (world.path / "ownership.json").is_file()),
        (4, "a passing gate and no failing one (run gate)",
         any(r["status"] == "pass" for r in results) and not any(r["status"] == "fail" for r in results)),
        (5, "owns a grammar (world.grammar)", (world.path / "world.grammar").is_file()),
    ]


def level(world: w.World, root=None) -> tuple[int, list[str]]:
    """The reached level and what is missing for the next one."""
    checks = rungs(world, root)
    reached = -1
    for lvl in range(len(LEVELS)):
        if all(met for l, _, met in checks if l == lvl):
            reached = lvl
        else:
            return reached, [req for l, req, met in checks if l == lvl and not met]
    return reached, []


@command("maturity", "the maturity level of each world", lambda p: p.add_argument("world", nargs="?"))
def cmd_maturity(ns) -> int:
    worlds = [w.load(ns.world)] if ns.world else w.list_worlds()
    for world in worlds:
        lvl, missing = level(world)
        name = LEVELS[lvl] if lvl >= 0 else "-"
        print(f"L{max(lvl, 0)} {name:11} {world.name} ({world.id})")
        if missing:
            print(f"   for L{lvl + 1} {LEVELS[lvl + 1]}: " + "; ".join(missing))
    return 0
