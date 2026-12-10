"""Step 02 - stable identity.

Names change, ids do not. A world gets an ``id8`` (8 base62 characters derived
from a seed) and every node folder gets an ``.id`` file. References use ids, so
renaming a folder breaks nothing.
"""

from __future__ import annotations

import hashlib
from pathlib import Path

from worlds import s01_world as w
from worlds.cli import command

ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
ID_FILE = ".id"


def id8(seed: str) -> str:
    """8 base62 characters from sha256(seed).

    At least one digit or capital letter, so an id never reads like a word
    suffix (``meadow-garden`` vs ``meadow-gA7kq2Lp``). Same seed, same id.
    """
    salt = 0
    while True:
        digest = hashlib.sha256(f"{seed}#{salt}".encode() if salt else seed.encode()).digest()
        n = int.from_bytes(digest, "big")
        out = ""
        for _ in range(8):
            n, r = divmod(n, 62)
            out += ALPHABET[r]
        if any(c.isdigit() or c.isupper() for c in out):
            return out
        salt += 1


def node_id(world: w.World, folder: Path) -> str:
    """The id of a node: its ``.id`` file, or its dotted path as a fallback."""
    marker = folder / ID_FILE
    if marker.is_file():
        return marker.read_text(encoding="utf-8").strip()
    return ".".join(folder.relative_to(world.source).parts)


def node_folders(world: w.World) -> list[Path]:
    """Every folder below ``source/``, parents before children."""
    return sorted((p for p in world.source.rglob("*") if p.is_dir()), key=lambda p: (len(p.parts), str(p)))


def assign_ids(world: w.World) -> list[tuple[Path, str]]:
    """Write an ``.id`` into every node folder that has none yet."""
    assigned = []
    for folder in node_folders(world):
        if not (folder / ID_FILE).is_file():
            nid = node_id(world, folder)
            w.write_text(folder / ID_FILE, nid + "\n")
            assigned.append((folder, nid))
    return assigned


# --- extension points of step 01 -------------------------------------------

def _name_with_id(name: str, folder_name: str) -> str:
    return f"{folder_name}-{id8(name)}"


def _init_id(world: w.World) -> None:
    world.descriptor["id"] = id8(world.descriptor["name"])


def _resolve_by_suffix(ref: str, root):
    for world in w.list_worlds(root):
        if world.path.name.endswith("-" + ref):
            return world
    return None


w.NAMERS.append(_name_with_id)
w.INITIALIZERS.append(_init_id)
w.RESOLVERS.append(_resolve_by_suffix)


# --- commands ----------------------------------------------------------------

def _world_arg(p):
    p.add_argument("world", help="world name, id8 or folder")


@command("ids", "give every node of a world a stable .id", _world_arg)
def cmd_ids(ns) -> int:
    world = w.load(ns.world)
    new = {folder for folder, _ in assign_ids(world)}
    for folder in node_folders(world):
        mark = "+" if folder in new else " "
        print(f"{mark} {node_id(world, folder):16} source/{folder.relative_to(world.source).as_posix()}")
    return 0


def _id8_args(p):
    p.add_argument("seed")


@command("id8", "print the id8 of a seed", _id8_args)
def cmd_id8(ns) -> int:
    print(id8(ns.seed))
    return 0
