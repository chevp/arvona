"""Step 05 - ownership and conflicts.

Every property has an owner: a person (``human``), the agent (``agent``) or
the world's own rules (``world``, step 11). ``ownership.json`` in the world
says who owns what. Agents and rules write through ``set_prop``, which refuses
a property they do not own and records the write. A build then attributes
every changed property to an actor; a change by someone who is not the owner
is a conflict - reported, never silently accepted, and the build exits 1.
"""

from __future__ import annotations

import json
from fnmatch import fnmatchcase

from worlds import s01_world as w
from worlds import s02_identity as ident
from worlds import s03_graph as graph
from worlds.cli import command

ACTORS = ("human", "agent", "world")


def policy(world: w.World) -> dict:
    return w.read_json(world.path / "ownership.json", {"default": "human", "rules": []})


def matches(pattern: str, kind: str, entity: str, prop: str) -> bool:
    """``<kind>.<entity>.<prop>``; ``*`` matches one whole field, ``**`` the rest.

    The entity id is itself dotted (``flora.oak``) and is never split, so
    ``plant.*.health`` matches it as one field.
    """
    kind_pat, _, rest = pattern.partition(".")
    if not fnmatchcase(kind, kind_pat):
        return False
    if rest in ("**", ""):
        return True
    entity_pat, _, prop_pat = rest.rpartition(".")
    return fnmatchcase(entity, entity_pat) and (prop_pat == "**" or fnmatchcase(prop, prop_pat))


def owners(world: w.World, kind: str, entity: str, prop: str) -> list[str]:
    pol = policy(world)
    for rule in pol.get("rules", []):
        if matches(rule["pattern"], kind, entity, prop):
            owner = rule["owner"]
            return owner if isinstance(owner, list) else [owner]
    default = pol.get("default", "human")
    return default if isinstance(default, list) else [default]


def _writes_file(world: w.World):
    return world.gen / "writes.json"


def node_folder(world: w.World, nid: str):
    for folder in ident.node_folders(world):
        if ident.node_id(world, folder) == nid:
            return folder
    raise SystemExit(f"no node '{nid}' in {world.name}")


def kind_of(world: w.World, nid: str) -> str:
    """The resolved kind - a node may inherit it from a kit (step 07)."""
    nodes = graph.read_nodes(world)
    if nid not in nodes:
        raise SystemExit(f"no node '{nid}' in {world.name}")
    return nodes[nid]["kind"]


def set_prop(world: w.World, actor: str, nid: str, prop: str, value) -> None:
    """The one way an agent or a world rule changes a property."""
    folder = node_folder(world, nid)
    raw = w.read_json(folder / "node.json", {}) or {}
    kind = kind_of(world, nid)
    allowed = owners(world, kind, nid, prop)
    if actor not in allowed:
        raise PermissionError(f"{actor} may not set {kind}.{nid}.{prop} (owner: {', '.join(allowed)})")
    raw.setdefault("props", {})[prop] = value
    w.write_json(folder / "node.json", raw)
    writes = w.read_json(_writes_file(world), {})
    writes[f"{nid}::{prop}"] = {"actor": actor, "value": value}
    w.write_json(_writes_file(world), writes)


def check_ownership(world: w.World, result: dict) -> None:
    """After-build hook: who made each change, and were they allowed to?"""
    writes = w.read_json(_writes_file(world), {})
    conflicts = []
    for change in result.get("changes", []):
        if change["op"] != "changed":
            continue
        rec = writes.get(f"{change['id']}::{change['prop']}")
        actor = rec["actor"] if rec and rec["value"] == change["new"] else "human"
        change["actor"] = actor
        allowed = owners(world, change["kind"], change["id"], change["prop"])
        if actor not in allowed:
            conflicts.append(change)
            result["messages"].append(
                f"[conflict] {change['kind']}.{change['id']}.{change['prop']} changed by {actor}, "
                f"owned by {', '.join(allowed)}: {json.dumps(change['old'])} -> {json.dumps(change['new'])}"
            )
    result["conflicts"] = conflicts
    if conflicts:
        result["exit"] = max(result["exit"], 1)
    w.write_json(_writes_file(world), {})


graph.AFTER_BUILD.insert(1, check_ownership)


# --- commands ----------------------------------------------------------------

def _set_args(p):
    p.add_argument("world")
    p.add_argument("node")
    p.add_argument("prop")
    p.add_argument("value", help="a JSON value: 0.8, \"oak\", true")
    p.add_argument("--as", dest="actor", default="agent", choices=[a for a in ACTORS if a != "human"])


@command("set", "change one property as the agent or the world", _set_args)
def cmd_set(ns) -> int:
    world = w.load(ns.world)
    try:
        value = json.loads(ns.value)
    except json.JSONDecodeError:
        value = ns.value
    try:
        set_prop(world, ns.actor, ns.node, ns.prop, value)
    except PermissionError as err:
        print(f"refused: {err}")
        return 1
    print(f"{ns.actor} set {ns.node}.{ns.prop} = {json.dumps(value)}")
    return 0


def _owner_args(p):
    p.add_argument("world")
    p.add_argument("node")
    p.add_argument("prop")


@command("owner", "who owns a property", _owner_args)
def cmd_owner(ns) -> int:
    world = w.load(ns.world)
    print(", ".join(owners(world, kind_of(world, ns.node), ns.node, ns.prop)))
    return 0
