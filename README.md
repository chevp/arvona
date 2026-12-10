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

## The example world

[`examples/meadow-W5vAIaN6`](examples/meadow-W5vAIaN6) is a small meadow with a pond, three
plants and a deer. Each chapter teaches it something new, so by the end it is
a world with a map, rules, gates and an agent that tends it.

## License

MIT, see [LICENSE](LICENSE).
