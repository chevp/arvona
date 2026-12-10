"""Step 03 - the folder is a graph, and the build is incremental.

Every folder under ``source/`` is a node; a folder depends on its children.
A node's hash covers its kind, its resolved props and its children's hashes -
not its folder name. A build re-makes only nodes whose hash changed and writes
them to ``gen/out/``. It also draws ``gen/map.svg``, so the world has something
to look at.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from worlds import s01_world as w
from worlds import s02_identity as ident
from worlds.cli import command

# Hooks of later steps.
# PROP_RESOLVERS: fn(world, node) -> None, may change node["props"] before hashing.
# AFTER_BUILD:    fn(world, result) -> None, runs after the graph is known and
#                 before the new snapshot is saved; may add result["messages"]
#                 and raise result["exit"].
PROP_RESOLVERS: list = []
AFTER_BUILD: list = []


def read_nodes(world: w.World) -> dict[str, dict]:
    """The graph as ``{id: {kind, name, props, children, folder}}``."""
    nodes: dict[str, dict] = {}
    by_folder: dict[Path, str] = {}
    for folder in ident.node_folders(world):
        nid = ident.node_id(world, folder)
        raw = w.read_json(folder / "node.json", {}) or {}
        node = {
            "kind": raw.get("kind", "group"),
            "name": folder.name,
            "props": dict(raw.get("props", {})),
            "children": [],
            "folder": folder.relative_to(world.source).as_posix(),
        }
        for key in raw:
            if key not in ("kind", "props"):
                node[key] = raw[key]
        nodes[nid] = node
        by_folder[folder] = nid
        if folder.parent in by_folder:
            nodes[by_folder[folder.parent]]["children"].append(nid)
    for node in nodes.values():
        for resolve in PROP_RESOLVERS:
            resolve(world, node)
    return nodes


def hashes(nodes: dict[str, dict]) -> dict[str, str]:
    """Bottom-up content hash; the folder name is deliberately not part of it."""
    done: dict[str, str] = {}

    def visit(nid: str) -> str:
        if nid not in done:
            node = nodes[nid]
            payload = {
                "kind": node["kind"],
                "props": node["props"],
                "children": sorted(visit(c) for c in node["children"]),
            }
            done[nid] = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()[:16]
        return done[nid]

    for nid in nodes:
        visit(nid)
    return done


def snapshot(nodes: dict[str, dict]) -> dict[str, dict]:
    return {nid: {k: n[k] for k in ("kind", "name", "props")} for nid, n in nodes.items()}


def build(world: w.World, dry_run: bool = False) -> dict:
    nodes = read_nodes(world)
    new_hashes = hashes(nodes)
    state_file = world.gen / "state.json"
    old_hashes = w.read_json(state_file, {})
    result = {
        "world": world,
        "nodes": nodes,
        "built": sorted(n for n, h in new_hashes.items() if old_hashes.get(n) != h),
        "reused": sorted(n for n, h in new_hashes.items() if old_hashes.get(n) == h),
        "dropped": sorted(set(old_hashes) - set(new_hashes)),
        "previous": w.read_json(world.gen / "snapshot.json"),
        "snapshot": snapshot(nodes),
        "messages": [],
        "exit": 0,
        "dry_run": dry_run,
    }
    if dry_run:
        return result
    out = world.gen / "out"
    for nid in result["built"]:
        node = nodes[nid]
        w.write_json(out / f"{nid}.json", {"id": nid, **{k: node[k] for k in ("kind", "props", "children")}})
    for nid in result["dropped"]:
        (out / f"{nid}.json").unlink(missing_ok=True)
    for hook in AFTER_BUILD:
        hook(world, result)
    w.write_json(world.gen / "snapshot.json", result["snapshot"])
    w.write_json(state_file, new_hashes)
    return result


# --- the map: something to look at -------------------------------------------

COLORS = {"water": "#5b9bd5", "plant": "#5aa469", "creature": "#c47f3d"}


def render_map(world: w.World, result: dict) -> None:
    """Draw every node with x/y as a circle; health fades a plant."""
    size = world.descriptor.get("size", [100, 80])
    scale = 6
    width, height = size[0] * scale, size[1] * scale
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" font-family="sans-serif" font-size="11">',
        f'<rect width="{width}" height="{height}" fill="#eef3e2"/>',
    ]
    for nid, node in sorted(result["nodes"].items(), key=lambda kv: kv[1]["kind"] != "water"):
        p = node["props"]
        if "x" not in p or "y" not in p:
            continue
        x, y = p["x"] * scale, p["y"] * scale
        color = COLORS.get(node["kind"], "#888")
        r = p.get("r", 2.2) * scale
        opacity = max(0.15, min(1.0, p.get("health", 1.0)))
        parts.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="{color}" fill-opacity="{opacity:.2f}"/>')
        if node["kind"] == "water":
            parts.append(f'<text x="{x:.0f}" y="{y + 4:.0f}" fill="#fff" text-anchor="middle">{nid}</text>')
        else:
            parts.append(f'<text x="{x + r + 3:.0f}" y="{y + 4:.0f}" fill="#333">{nid.split(".")[-1]}</text>')
    parts.append(f'<text x="8" y="{height - 8}" fill="#666">{world.name} ({world.id})</text>')
    parts.append("</svg>")
    w.write_text(world.gen / "map.svg", "\n".join(parts) + "\n")


AFTER_BUILD.append(render_map)


# --- command -----------------------------------------------------------------

def _build_args(p):
    p.add_argument("world")
    p.add_argument("--dry-run", action="store_true", help="show the graph, write nothing")


@command("build", "build a world incrementally into gen/", _build_args)
def cmd_build(ns) -> int:
    world = w.load(ns.world)
    result = build(world, ns.dry_run)
    if ns.dry_run:
        for nid, node in sorted(result["nodes"].items(), key=lambda kv: kv[1]["folder"]):
            depth = node["folder"].count("/")
            mark = "*" if nid in result["built"] else " "
            print(f"{mark} {'  ' * depth}{nid} ({node['kind']})")
        print(f"{len(result['built'])} would be built, {len(result['reused'])} reused")
        return 0
    print(f"built {len(result['built'])}, reused {len(result['reused'])}, dropped {len(result['dropped'])}")
    for nid in result["built"]:
        print(f"  built  {nid}")
    for line in result["messages"]:
        print(line)
    return result["exit"]
