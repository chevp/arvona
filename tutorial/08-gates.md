# 08 - Quality gates as data

**Idea:** a problem that must not come back becomes a gate - a line of data
that one runner checks, cheaply and every time.

The chapters so far each found a kind of problem: a conflict (05), drift
(06), a fork (07). Each has its own command. An agent cannot be expected to
remember all of them, and a person cannot read every output after every
step. Gates gather them into one answer: *is this world still fine?*

## Gates are data

[`gates/gates.json`](../gates/gates.json):

```json
{ "id": "G3", "title": "no plant needs care", "kind": "measured", "worlds": "*",
  "check": { "fact": "min_health", "op": ">=", "token": "plant.health.min" } }
```

| Kind | Reads | Example |
|---|---|---|
| `contract` | a file must exist | G1: the world has a README |
| `measured` | a fact from `data/facts.json` against a value or a token | G3: `min_health >= plant.health.min` |
| `conflict` | the outcome of the last build | G4: no ownership conflict |
| `tokens` | the drift check of chapter 06 | G5 |
| `kits` | the fork check of chapter 07 | G6 |

G3 does not repeat `0.5`; it names the token. Change the token and every
gate that uses it follows.

A gate **reads**; it never re-runs the expensive work. A measured gate reads
the fact that `measure` wrote. That keeps the whole check fast enough to run
after every single step an agent takes.

## Try it

```
python -m worlds gate
```

```
PASS G1   W5vAIaN6  a world explains itself: README.md
...
SKIP G4   W5vAIaN6  the last build had no conflict: not built yet
...
7 of 7 not failing
```

`skip` means "nothing to judge yet", not "fine". Now let the fern wilt, as
the agent, and look again:

```
python -m worlds build meadow
python -m worlds set meadow flora.fern health 0.3
python -m worlds measure meadow
python -m worlds build meadow
python -m worlds gate
```

```
FAIL G3   W5vAIaN6  no plant needs care: min_health = 0.3, needs >= 0.5 (token plant.health.min)
6 of 7 not failing
```

The runner exits with 1 and writes `gates/results/latest.json`. Restore the
fern (`git checkout -- examples`) when you are done.

## How the code is built

[`worlds/s08_gates.py`](../worlds/s08_gates.py) reuses what is there:
`s06_tokens.check_tokens`, `s07_kits.forks`, and one more after-build hook
that leaves `gen/last_build.json` behind for the conflict gate.

## Rule for agents

A finding that must not regress becomes a gate - in the same change that
fixes it. Then the next agent cannot quietly bring it back.

## What is missing

Gates say whether a world is *fine*. They do not say how *far along* it is:
a world with a README and nothing else passes G1 just as well as the meadow.
Chapter 09 adds a maturity ladder.
