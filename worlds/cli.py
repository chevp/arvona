"""Command registry. Each step module adds its commands with ``@command``."""

from __future__ import annotations

import argparse
import importlib
import pkgutil
import sys
from typing import Callable

_COMMANDS: dict[str, tuple[Callable, Callable | None, str]] = {}


def command(name: str, help: str, args: Callable | None = None):
    """Register ``fn(ns) -> int`` as ``python -m worlds <name>``."""

    def deco(fn: Callable) -> Callable:
        _COMMANDS[name] = (fn, args, help)
        return fn

    return deco


def load_steps() -> None:
    """Import every module of the package so each step can register itself."""
    import worlds

    for info in sorted(pkgutil.iter_modules(worlds.__path__), key=lambda m: m.name):
        if info.name not in ("cli", "__main__"):
            importlib.import_module(f"worlds.{info.name}")


def main(argv: list[str] | None = None) -> int:
    load_steps()
    parser = argparse.ArgumentParser(prog="worlds", description="Worlds for agents, step by step.")
    sub = parser.add_subparsers(dest="cmd", metavar="<command>")
    for name in sorted(_COMMANDS):
        fn, add_args, help_text = _COMMANDS[name]
        p = sub.add_parser(name, help=help_text, description=help_text)
        if add_args:
            add_args(p)
        p.set_defaults(_fn=fn)
    ns = parser.parse_args(argv)
    if not getattr(ns, "_fn", None):
        parser.print_help()
        return 0
    return int(ns._fn(ns) or 0)


if __name__ == "__main__":
    sys.exit(main())
