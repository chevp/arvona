"""Step 04 - the semantic diff.

Two snapshots of the same world give four kinds of change instead of one
"hash changed": added, removed, renamed and changed (per property). Because
nodes have stable ids (step 02), a rename is a rename and not a remove plus
an add.
"""

from __future__ import annotations

import json
import time

from worlds import s01_world as w
from worlds import s03_graph as graph
from worlds.cli import command


def diff(before: dict | None, after: dict) -> list[dict]:
    before = before or {}
    changes: list[dict] = []
    for nid in sorted(set(after) - set(before)):
        changes.append({"op": "added", "id": nid, "kind": after[nid]["kind"]})
    for nid in sorted(set(before) - set(after)):
        changes.append({"op": "removed", "id": nid, "kind": before[nid]["kind"]})
    for nid in sorted(set(before) & set(after)):
        old, new = before[nid], after[nid]
        if old["name"] != new["name"]:
            changes.append({"op": "renamed", "id": nid, "old": old["name"], "new": new["name"]})
        if old["kind"] != new["kind"]:
            changes.append({"op": "changed", "id": nid, "kind": new["kind"], "prop": "kind", "old": old["kind"], "new": new["kind"]})
        for prop in sorted(set(old["props"]) | set(new["props"])):
            a, b = old["props"].get(prop), new["props"].get(prop)
            if a != b:
                changes.append({"op": "changed", "id": nid, "kind": new["kind"], "prop": prop, "old": a, "new": b})
    return changes


def describe(change: dict) -> str:
    op, nid = change["op"], change["id"]
    if op in ("added", "removed"):
        return f"{op}: {change['kind']} {nid}"
    if op == "renamed":
        return f"renamed: {nid} {change['old']} -> {change['new']}"
    return f"changed: {nid}.{change['prop']} {json.dumps(change['old'])} -> {json.dumps(change['new'])}"


def record_changes(world: w.World, result: dict) -> None:
    """After-build hook: attach the diff and append it to the world's history."""
    changes = diff(result["previous"], result["snapshot"])
    result["changes"] = changes
    if result["previous"] is None:
        result["messages"].append("[diff] first build, nothing to compare")
        return
    for change in changes:
        result["messages"].append("[diff] " + describe(change))
    if changes:
        line = json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%S"), "changes": changes})
        with open(world.gen / "history.jsonl", "a", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")


# Runs before every hook of a later step, so they can read result["changes"].
graph.AFTER_BUILD.insert(0, record_changes)


@command("diff", "what changed in source since the last build", lambda p: p.add_argument("world"))
def cmd_diff(ns) -> int:
    world = w.load(ns.world)
    result = graph.build(world, dry_run=True)
    changes = diff(result["previous"], result["snapshot"])
    if result["previous"] is None:
        print("no build yet; every node is new")
    for change in changes:
        print(describe(change))
    if not changes:
        print("no changes")
    return 0
