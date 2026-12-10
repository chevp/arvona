# 09 - The maturity ladder

**Idea:** how far along a world is gets one answer, computed from disk, with
the exact list of what is missing for the next rung.

"Is this world ready?" gets a different answer from everyone you ask - and
an agent asked the same question just guesses. A ladder of rungs, each
checked from files only, turns it into a number and a to-do list.

## The ladder

| Level | Name | Needs, in addition to the level below |
|---|---|---|
| L0 | ad hoc | a folder with `world.json` |
| L1 | documented | `README.md` and something to look at (`gen/map.svg`) |
| L2 | reusable | uses a registered kit (chapter 07) |
| L3 | systematic | a stable id, measured facts (`data/facts.json`), and findable: a token or a gate names it |
| L4 | governed | an ownership contract and a passing gate, none failing (chapters 05, 08) |
| L5 | generative | owns a grammar: meaning in, world out (chapter 10) |

The rungs are cumulative. The first missing rung stops the climb, even if a
higher one happens to be met.

## Try it

```
python -m worlds new garden
python -m worlds maturity
```

```
L0 ad hoc      garden (x5mu1XGH)
   for L1 documented: something to look at (gen/map.svg, run build)
L0 ad hoc      meadow (W5vAIaN6)
   for L1 documented: something to look at (gen/map.svg, run build)
```

Even the meadow starts at L0 in a fresh clone: `gen/` is not checked in, so
there is nothing to look at yet. Build it, then run the gates:

```
python -m worlds build meadow
python -m worlds maturity meadow      # L3, missing: a passing gate
python -m worlds gate
python -m worlds maturity meadow      # L4, missing: a grammar
```

Delete `examples/garden-x5mu1XGH` when you are done.

## Why this matters for agents

The `missing` line is a ready-made next step. An agent that does not know
what to do in a world can always climb: build to reach L1, measure to reach
L3, run the gates to reach L4. Chapter 11 uses exactly that.

## How the code is built

[`worlds/s09_maturity.py`](../worlds/s09_maturity.py) is one list of
`(level, requirement, met)` tuples. Every requirement is a check that earlier
chapters made possible - the ladder is a summary of the tutorial so far.

## What is missing

L5. So far every node of the meadow was written by hand. Chapter 10 lets a
world be described by what it *means* and compiles the rest.
