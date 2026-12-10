# 10 - A grammar: meaning in, world out

**Idea:** describe a world by what it means, and let a compiler resolve the
meaning into nodes. That is the top rung of the ladder: the world is
*generative*.

Placing sixteen plants by coordinates is tedious for a person and
error-prone for an agent. "Five birches around the pool" is neither. A
grammar is a small language in the world's own words, plus a resolver that
turns each sentence into nodes - using the kits (chapter 07), so the grammar
can only speak about things that exist.

## The second example world

[`examples/brook-FBiM3zHb/world.grammar`](../examples/brook-FBiM3zHb/world.grammar):

```
size 120 x 80

water brook at 24 44 radius 7
water pool at 86 34 radius 11

grow 5 birch around pool
grow 4 reed near brook
grow 3 fern scattered
roam 2 fox
```

| Sentence | Becomes |
|---|---|
| `size W x H` | the map size in `world.json` |
| `water <name> at X Y radius R` | a `water` node |
| `grow N <species> around <water>` | N plants on a ring around the water |
| `grow N <species> near <water>` | N plants somewhere close to it |
| `grow N <species> scattered` | N plants anywhere dry |
| `roam N <species>` | N creatures from the `fauna` kit |

## Try it

```
python -m worlds compile brook
python -m worlds build brook
python -m worlds maturity
```

```
compiled 16 nodes, kept 0 props owned by the agent or the world
...
L5 generative  brook (FBiM3zHb)
L4 governed    meadow (W5vAIaN6)
```

Open `examples/brook-FBiM3zHb/gen/map.svg`. Compile again: the same grammar
gives the same world, because placement is seeded by the world's id8.

Ask for something no kit has:

```
grow 2 palm scattered
```

```
[grammar] line 12: kit 'flora' has no 'palm'
```

## Design and state

A compile rewrites `source/`. What about the agent's work? Let the agent
lower a birch's health, then compile again:

```
python -m worlds set brook flora.birch-1 health 0.6
python -m worlds compile brook
```

```
compiled 16 nodes, kept 1 props owned by the agent or the world
```

The compile asks the ownership contract (chapter 05) for every prop it is
about to overwrite and keeps the ones a person does not own. The grammar
decides the *design*; the agent keeps the *state*. Neither undoes the other.

## How the code is built

[`worlds/s10_grammar.py`](../worlds/s10_grammar.py) is a parser (one regular
expression per sentence) and a resolver. Errors name their line. The map
also got slightly shorter labels in this step, because the brook has more
nodes than the meadow.

## What is missing

Everything is in place for an agent: a world it can find, read, change
safely, check and climb. But no agent lives here yet. Chapter 11 adds one.
