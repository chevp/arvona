"""Step 07 - kits: shared building blocks.

A kit is a named set of templates that many worlds use. A node says
``"kit": "flora/oak"`` and inherits the kit's kind and props; its own props
win. ``kits/kits.json`` gives every kit a name, a layer, an owner and a
status. A world that keeps its own copy of a registered kit is a fork and is
reported, because copies drift.
"""

from __future__ import annotations

from worlds import s01_world as w
from worlds import s03_graph as graph
from worlds.cli import command

LAYERS = ("primitive", "component", "grammar")
STATUSES = ("draft", "canonical", "superseded")


def registry(root=None) -> dict:
    root = root or w.find_root()
    return w.read_json(root / "kits" / "kits.json", {})


def templates(kit: str, root=None) -> dict:
    root = root or w.find_root()
    entry = registry(root).get(kit)
    if not entry:
        raise KeyError(f"no kit '{kit}' in kits/kits.json")
    return w.read_json(root / entry["file"], {})


def use(ref: str, root=None) -> dict:
    """``flora/oak`` -> the template ``oak`` of the kit ``flora``."""
    kit, _, name = ref.partition("/")
    tpl = templates(kit, root).get(name)
    if tpl is None:
        raise KeyError(f"kit '{kit}' has no '{name}'")
    return tpl


def resolve_kit(world: w.World, node: dict) -> None:
    """Prop resolver: kit props first, the node's own props on top."""
    ref = node.get("kit")
    if not ref:
        return
    tpl = use(ref)
    if node["kind"] == "group":
        node["kind"] = tpl.get("kind", "group")
    node["props"] = {**tpl.get("props", {}), **node["props"]}


graph.PROP_RESOLVERS.append(resolve_kit)


def usage(root=None) -> dict[str, list[str]]:
    """Which world nodes use which kit."""
    used: dict[str, list[str]] = {}
    for world in w.list_worlds(root):
        for nid, node in graph.read_nodes(world).items():
            if node.get("kit"):
                used.setdefault(node["kit"].split("/")[0], []).append(f"{world.id}:{nid}")
    return used


def forks(root=None) -> list[str]:
    """A world-local ``kits/<name>.json`` next to a registered kit is a fork."""
    names = set(registry(root))
    found = []
    for world in w.list_worlds(root):
        for local in sorted((world.path / "kits").glob("*.json")):
            if local.stem in names:
                found.append(f"{world.id}: {local.relative_to(world.path).as_posix()} copies kit '{local.stem}'")
    return found


@command("kits", "list kits, who uses them and which worlds fork them")
def cmd_kits(ns) -> int:
    used = usage()
    for name, entry in registry().items():
        print(f"{name:10} {entry['layer']:10} {entry['status']:10} {len(templates(name))} templates, "
              f"used by {len(used.get(name, []))} nodes")
    found = forks()
    for line in found:
        print(f"[fork] {line}")
    return 1 if found else 0
