# 06 - Measured facts and tokens

**Idea:** a number that matters is written down once, together with where
it came from. If the written value and its source disagree, that is a
finding.

Worlds are full of numbers: how healthy is "healthy enough", how many plants
the meadow has, how large the map is. Copied into a README, a prompt or a
test, they drift apart silently. An agent reading the README then works with
a value that stopped being true weeks ago.

## Facts: what a world is

```
python -m worlds measure meadow
```

writes `data/facts.json` into the world:

```json
{ "nodes": 8, "plants": 3, "creatures": 1, "min_health": 0.7, "avg_health": 0.8, ... }
```

Unlike `gen/`, `data/` is **checked in**. A fact is evidence: it says what
was measured at the time it was measured, and a reviewer can see it change in
a diff.

## Tokens: values everyone agrees on

[`tokens/core.json`](../tokens/core.json) holds the values that more than one
place relies on. Each token is one of two kinds:

| Kind | Has | Example |
|---|---|---|
| decided | `decided`: the reason a person chose it | `plant.health.min = 0.5`, "below this a plant needs care" |
| measured | `source`: a pointer to the fact | `meadow.plants = 3`, from `W5vAIaN6:data/facts.json#plants` |

A source pointer is `<world-id8>:<file>#<dotted.key>`. It uses the id8 from
chapter 02, so it survives renaming the world's folder.

## Try it

```
python -m worlds tokens
```

Before the first `measure`, the measured tokens have no source to read and
`tokens` exits with 1. After `measure`, everything agrees and it exits with 0.

Add a fourth plant (the rose from chapter 04), measure again, check again:

```
[drift] meadow.plants: written 3, measured 4
```

Either the meadow is wrong (remove the rose) or the token is (raise it to
4). Which one is a decision - and that is the point: drift turns a silent
disagreement into a decision someone has to make. Remove the rose and
measure again when you are done.

## How the code is built

[`worlds/s06_tokens.py`](../worlds/s06_tokens.py) offers `token(name)` to the
later steps: chapter 08 reads its thresholds from here instead of repeating
`0.5`.

## What is missing

Every world describes its plants from scratch. A second world with oaks would
copy the oak's numbers, and the copies would drift like any other copy.
Chapter 07 adds kits: shared building blocks.
