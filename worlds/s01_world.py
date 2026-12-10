"""Step 01 - a world is a folder.

Everything an agent needs to work in a world is on disk, in one folder:
a descriptor (``world.json``), a README for people, authored ``source/`` and
generated ``gen/``. Nothing lives in a chat, a database or someone's head.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path

from worlds.cli import command

MARKER = "arvona.json"


def find_root(start: Path | None = None) -> Path:
    """The playground root is the nearest folder holding ``arvona.json``."""
    env = os.environ.get("ARVONA_ROOT")
    if env:
        return Path(env).resolve()
    here = (start or Path.cwd()).resolve()
    for folder in (here, *here.parents):
        if (folder / MARKER).is_file():
            return folder
    raise SystemExit(f"no {MARKER} found above {here}; run inside the playground or set ARVONA_ROOT")


def read_json(path: Path, default=None):
    if not path.is_file():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data) -> None:
    write_text(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def write_text(path: Path, text: str) -> None:
    """Write UTF-8 with LF line endings on every platform."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


@dataclass
class World:
    path: Path
    descriptor: dict

    @property
    def name(self) -> str:
        return self.descriptor.get("name", self.path.name)

    @property
    def id(self) -> str:
        return self.descriptor.get("id", self.path.name)

    @property
    def source(self) -> Path:
        return self.path / "source"

    @property
    def gen(self) -> Path:
        return self.path / "gen"

    def save(self) -> None:
        write_json(self.path / "world.json", self.descriptor)


def worlds_dir(root: Path | None = None) -> Path:
    root = root or find_root()
    return root / read_json(root / MARKER, {}).get("worlds", "examples")


def list_worlds(root: Path | None = None) -> list[World]:
    base = worlds_dir(root)
    found = []
    for desc in sorted(base.glob("*/world.json")):
        found.append(World(desc.parent, read_json(desc)))
    return found


def load(ref: str, root: Path | None = None) -> World:
    """Load a world by folder path or by name. Step 02 adds lookup by id."""
    path = Path(ref)
    if (path / "world.json").is_file():
        return World(path.resolve(), read_json(path / "world.json"))
    for world in list_worlds(root):
        if ref in (world.name, world.path.name, world.id):
            return world
    for resolver in RESOLVERS:
        world = resolver(ref, root)
        if world:
            return world
    raise SystemExit(f"no world '{ref}'")


# Later steps add ways to find a world (by id8 suffix, ...).
RESOLVERS: list = []

README = """# {name}

A world for agents. Created with `python -m worlds new {name}`.

- `world.json` - the descriptor: who this world is
- `source/` - what people author; every folder is a node
- `gen/` - what tools generate; safe to delete
"""


def create(name: str, root: Path | None = None) -> World:
    folder_name = name
    for namer in NAMERS:
        folder_name = namer(name, folder_name)
    path = worlds_dir(root) / folder_name
    if path.exists():
        raise SystemExit(f"{path} exists")
    (path / "source").mkdir(parents=True)
    world = World(path, {"name": name})
    for init in INITIALIZERS:
        init(world)
    world.save()
    write_text(path / "README.md", README.format(name=name))
    return world


# Later steps refine how a new world is named and what it starts with.
NAMERS: list = []
INITIALIZERS: list = []


def _new_args(p):
    p.add_argument("name")


@command("new", "create a new world", _new_args)
def cmd_new(ns) -> int:
    world = create(ns.name)
    print(f"created {world.path}")
    return 0


@command("list", "list the worlds of the playground")
def cmd_list(ns) -> int:
    for world in list_worlds():
        print(f"{world.id:32} {world.name:16} {world.path.name}")
    return 0
