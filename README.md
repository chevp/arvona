# Arvona

**Worlds for agents, built step by step.**

Arvona is a tutorial playground. It shows how to build a *world*: a folder
that an AI agent can work in on its own. You start with a plain folder and,
one step at a time, add the parts that make it safe and useful for an agent:
stable identity, a graph with incremental builds, a semantic diff, ownership,
measured tokens, shared kits, quality gates, a maturity ladder, a grammar, and
finally the agent itself.

Every step is one chapter in [`tutorial/`](tutorial/), one module in
[`worlds/`](worlds/) and one git tag (`step-01`, `step-02`, ...). Check out a
tag to see the playground exactly as it was at that step, or read the diff
between two tags to see what one idea costs in code.

```
git checkout step-03        # the playground after chapter 3
git diff step-03 step-04    # everything chapter 4 adds
```

No dependencies: Python 3.10+ and its standard library, on Windows, macOS and
Linux.

## Quick start

```
git clone https://github.com/chevp/arvona.git
cd arvona
python -m worlds list
python -m worlds --help
```

## Chapters

| # | Chapter | Idea |
|---|---|---|
| 01 | [A world is a folder](tutorial/01-a-world-is-a-folder.md) | Everything an agent needs is on disk |
| 02 | [Stable identity](tutorial/02-stable-identity.md) | Names change, ids do not |
| 03 | [The folder is a graph](tutorial/03-the-folder-is-a-graph.md) | Incremental builds; renames cost nothing |
| 04 | [The semantic diff](tutorial/04-semantic-diff.md) | Added, removed, renamed, changed |
| 05 | [Ownership and conflicts](tutorial/05-ownership.md) | Every property has an owner |
| 06 | [Measured facts and tokens](tutorial/06-tokens.md) | Values with a source; drift is a finding |
| 07 | [Kits](tutorial/07-kits.md) | Shared building blocks; copies are forks |
| 08 | [Quality gates as data](tutorial/08-gates.md) | A problem that must not come back is a gate |
| 09 | [The maturity ladder](tutorial/09-maturity.md) | L0 to L5, computed from disk |
| 10 | [A grammar](tutorial/10-grammar.md) | Meaning in, world out |
| 11 | [An agent lives in the world](tutorial/11-the-agent.md) | Observe, decide, act, journal |
| 12 | [The hub](tutorial/12-the-hub.md) | A person sees what the agent sees |

## The example worlds

| World | Shows |
|---|---|
| [`meadow-W5vAIaN6`](examples/meadow-W5vAIaN6) | a pond, three plants and a deer, written by hand. Every chapter teaches it something new; it ends at L4 *governed* with an agent that tends it. |
| [`brook-FBiM3zHb`](examples/brook-FBiM3zHb) | compiled from [`world.grammar`](examples/brook-FBiM3zHb/world.grammar) in chapter 10; it reaches L5 *generative*. |

## Five minutes, all chapters

```
python -m worlds build meadow             # 03: graph, incremental build, gen/map.svg
python -m worlds diff meadow              # 04: what changed since the last build
python -m worlds set meadow flora.fern health 0.4    # 05: write as the agent
python -m worlds measure meadow           # 06: facts to data/facts.json
python -m worlds kits                     # 07: shared building blocks
python -m worlds gate                     # 08: G3 fails - the fern needs care
python -m worlds agent meadow --steps 6 --tick       # 11: the agent repairs it
python -m worlds compile brook            # 10: a world from a grammar
python -m worlds build brook
python -m worlds gate
python -m worlds maturity                 # 09: brook L5, meadow L4
python -m worlds hub                      # 12: open gen/hub.html
git checkout -- examples                  # back to the start
```

## Layout

```
arvona.json      marks the playground root
worlds/          the code: one module per chapter (s01_world.py ... s12_hub.py)
tutorial/        the chapters
examples/        the worlds
kits/            shared building blocks          (chapter 07)
tokens/          values everyone agrees on        (chapter 06)
gates/           quality gates as data            (chapter 08)
policies/        an example agent policy program  (chapter 11)
tests/           walks the tutorial: python -m unittest discover tests
```

Each module registers its commands and hooks itself, so a chapter adds a
file and rarely edits one. Where a chapter does edit an earlier file, its
text says why.

## Where the ideas come from

The concepts are distilled from a private lab of content worlds that AI
agents build and maintain: stable `id8` names, folder graphs with semantic
diffs and per-property ownership, tokens with sources, kits, gates as data
and a maturity ladder computed from disk. Arvona rebuilds them from scratch,
small enough to read in an afternoon, with a meadow instead of a game.

## License

MIT, see [LICENSE](LICENSE).
