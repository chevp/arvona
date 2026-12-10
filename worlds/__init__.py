"""A playground for building worlds that agents can work in.

Every module in this package is one tutorial step. A module registers its
commands with ``cli.command`` and, where it reacts to a build, its hooks with
``graph.after_build``. Adding a step therefore adds a file; it rarely edits one.
"""

__version__ = "0.1.0"
