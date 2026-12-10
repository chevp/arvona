"""Step 10 - a grammar: meaning in, world out.

``world.grammar`` describes a world by what it means ("grow 4 birch around
the pool") instead of by coordinates. ``compile`` resolves every word against
the kits (step 07) and writes the nodes into ``source/``. Same grammar, same
world: placement is seeded by the world id, so a compile is reproducible.
Props that a person does not own (a plant's health, owned by the agent) are
kept across compiles - the grammar decides the design, not the state.
"""

from __future__ import annotations

import math
import random
import re
import shutil

from worlds import s01_world as w
from worlds import s02_identity as ident
from worlds import s05_ownership as own
from worlds import s07_kits as kits
from worlds.cli import command

GRAMMAR = "world.grammar"

STATEMENTS = [
    ("size", re.compile(r"^size (\d+) x (\d+)$")),
    ("water", re.compile(r"^water (\w+) at (\d+) (\d+) radius (\d+)$")),
    ("grow", re.compile(r"^grow (\d+) (\w+) (around|near) (\w+)$")),
    ("scatter", re.compile(r"^grow (\d+) (\w+) scattered$")),
    ("roam", re.compile(r"^roam (\d+) (\w+)$")),
]


class GrammarError(Exception):
    pass


def parse(text: str) -> list[tuple[int, str, tuple]]:
    out = []
    for no, raw in enumerate(text.splitlines(), 1):
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        for name, rx in STATEMENTS:
            m = rx.match(line)
            if m:
                out.append((no, name, m.groups()))
                break
        else:
            raise GrammarError(f"line {no}: cannot read '{line}'")
    return out


def compile_world(world: w.World) -> dict[str, dict]:
    """Resolve the grammar into ``{node path: node.json}``."""
    statements = parse((world.path / GRAMMAR).read_text(encoding="utf-8"))
    size = world.descriptor.get("size", [100, 80])
    waters: dict[str, dict] = {}
    placed: list[tuple[int, int]] = []
    nodes: dict[str, dict] = {}

    def rng(no: int) -> random.Random:
        return random.Random(f"{world.id}:{no}")

    def kit_ref(kit: str, species: str, no: int) -> str:
        ref = f"{kit}/{species}"
        try:
            kits.use(ref)
        except KeyError as err:
            raise GrammarError(f"line {no}: {err.args[0]}") from None
        return ref

    def clamp(x: float, y: float) -> tuple[int, int]:
        return max(2, min(size[0] - 2, round(x))), max(2, min(size[1] - 2, round(y)))

    for no, name, g in statements:
        if name == "size":
            size = [int(g[0]), int(g[1])]
        elif name == "water":
            water = {"x": int(g[1]), "y": int(g[2]), "r": int(g[3])}
            waters[g[0]] = water
            nodes[f"water/{g[0]}"] = {"kind": "water", "props": water}
        elif name in ("grow", "scatter", "roam"):
            count, species = int(g[0]), g[1]
            kit = "fauna" if name == "roam" else "flora"
            ref = kit_ref(kit, species, no)
            r = rng(no)
            for i in range(1, count + 1):
                if name == "grow" and g[3] not in waters:
                    raise GrammarError(f"line {no}: no water '{g[3]}' declared above")
                for _try in range(30):  # keep things apart and out of the water
                    if name == "grow":
                        target = waters[g[3]]
                        if g[2] == "around":
                            angle = 2 * math.pi * i / count + r.uniform(-0.2, 0.2)
                            dist = target["r"] + 6
                        else:
                            angle = r.uniform(0, 2 * math.pi)
                            dist = target["r"] + r.uniform(3, 12)
                        x, y = target["x"] + dist * math.cos(angle), target["y"] + dist * math.sin(angle)
                    else:
                        x, y = r.uniform(6, size[0] - 6), r.uniform(6, size[1] - 6)
                    x, y = clamp(x, y)
                    dry = all(math.dist((x, y), (o["x"], o["y"])) >= o["r"] + 4 for o in waters.values())
                    if dry and all(math.dist((x, y), p) >= 7 for p in placed):
                        break
                placed.append((x, y))
                props = {"x": x, "y": y}
                if kit == "flora":
                    props["health"] = 1.0
                nodes[f"{kit}/{species}-{i}"] = {"kit": ref, "props": props}
    world.descriptor["size"] = size
    return nodes


def write_compiled(world: w.World, nodes: dict[str, dict]) -> dict[str, int]:
    """Replace ``source/`` with the compiled nodes, keeping non-human state."""
    kept: dict[str, dict] = {}
    for folder in ident.node_folders(world):
        raw = w.read_json(folder / "node.json")
        if raw:
            kept[folder.relative_to(world.source).as_posix()] = raw
    shutil.rmtree(world.source, ignore_errors=True)
    world.source.mkdir(parents=True)
    stats = {"nodes": 0, "kept": 0}
    for path, node in sorted(nodes.items()):
        old = kept.get(path)
        if old:
            kind = node.get("kind") or kits.use(node["kit"]).get("kind", "group")
            nid = path.replace("/", ".")
            for prop, value in old.get("props", {}).items():
                if "human" not in own.owners(world, kind, nid, prop) and prop in node["props"]:
                    if node["props"][prop] != value:
                        node["props"][prop] = value
                        stats["kept"] += 1
        w.write_json(world.source / path / "node.json", node)
        stats["nodes"] += 1
    ident.assign_ids(world)
    world.save()
    return stats


@command("compile", "compile a world's grammar into source/", lambda p: p.add_argument("world"))
def cmd_compile(ns) -> int:
    world = w.load(ns.world)
    if not (world.path / GRAMMAR).is_file():
        print(f"{world.name} has no {GRAMMAR}")
        return 1
    try:
        nodes = compile_world(world)
    except GrammarError as err:
        print(f"[grammar] {err}")
        return 1
    stats = write_compiled(world, nodes)
    print(f"compiled {stats['nodes']} nodes, kept {stats['kept']} props owned by the agent or the world")
    return 0
