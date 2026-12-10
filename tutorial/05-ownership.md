# 05 - Ownership and conflicts

**Idea:** every property has an owner. A change by someone else is a
conflict - reported, never silently accepted.

Once an agent works in a world, two hands are on the same files: the person
who designs the world and the agent that tends it. Without a rule about who
decides what, the last writer wins and nobody notices. Ownership turns that
into an explicit contract.

## The contract

`examples/meadow-W5vAIaN6/ownership.json`:

```json
{
  "default": "human",
  "rules": [
    { "pattern": "plant.*.health", "owner": ["agent", "world"] },
    { "pattern": "creature.*.x",   "owner": "world" },
    { "pattern": "creature.*.y",   "owner": "world" }
  ]
}
```

Read it as: a person designs the meadow (species, positions, the pond); the
agent and the world's own rules look after a plant's health; only the world
moves creatures (chapter 11). The first matching rule wins.

A pattern has three fields, `<kind>.<entity>.<property>`. `*` matches one
whole field and `**` the rest. The entity id is dotted itself (`flora.oak`)
and is never split, so `plant.*.health` matches it as one field.

## Two guards

1. **Before the write.** The agent and the world never edit files directly;
   they call `set_prop` (`python -m worlds set`). It refuses a property they
   do not own, and it records the write.
2. **After the write.** A build attributes every `changed` property from the
   diff (chapter 04) to an actor: the recorded writer if the value matches,
   otherwise `human`. An actor who is not the owner is a conflict, and the
   build exits with 1.

## Try it

```
python -m worlds build meadow
python -m worlds owner meadow flora.fern health        # agent, world
python -m worlds set meadow flora.fern health 0.95     # agent set ... = 0.95
python -m worlds set meadow flora.fern x 30            # refused: ... (owner: human)
python -m worlds build meadow                          # changed ... 0.7 -> 0.95, exit 0
```

Now play the person and change the fern's health by hand to `0.6`:

```
python -m worlds build meadow
```

```
[diff] changed: flora.fern.health 0.95 -> 0.6
[conflict] plant.flora.fern.health changed by human, owned by agent, world: 0.95 -> 0.6
```

The build still runs - nothing is thrown away - but it exits with 1, so a
script, a CI job or an agent loop stops there. The conflict is not stored;
it is derived from the diff on every build. It is resolved when one side
takes the value over, for example by changing the rule in `ownership.json`.

## How the code is built

[`worlds/s05_ownership.py`](../worlds/s05_ownership.py) adds the second
after-build hook, right behind the diff. It reads `result["changes"]` and
writes `result["conflicts"]`.

## Rule for agents

An agent writes only through the world's own write path. That is not a
limitation of the agent; it is what lets a person trust it.

## What is missing

The meadow has numbers everywhere - plant sizes, health thresholds, map
scale - and they live scattered across files. If two places disagree, nobody
finds out. Chapter 06 adds tokens.
