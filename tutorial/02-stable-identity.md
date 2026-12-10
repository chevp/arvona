# 02 - Stable identity

**Idea:** names change, ids do not. Refer to things by id, never by folder
name.

People rename folders all the time: `oak` becomes `old-oak`, `meadow` becomes
`spring-meadow`. If an agent remembered "the plant in `flora/oak`", the next
rename turns that memory into a broken link. Worse, a renamed thing looks
like "one thing deleted, another one created", and its history is gone.

## Two kinds of id

| Who | Id | Where it lives |
|---|---|---|
| a world | `id8`: 8 base62 characters from `sha256(name)` | `world.json` and the folder suffix `meadow-W5vAIaN6` |
| a node | its first dotted path, frozen | an `.id` file in the node folder |

```
python -m worlds id8 meadow       # W5vAIaN6 - same seed, same id, on every machine
```

An `id8` always contains a digit or a capital letter, so `meadow-W5vAIaN6`
never reads like an ordinary word suffix such as `meadow-garden`.

## Try it

Give every node of the meadow an `.id`:

```
python -m worlds ids meadow
```

```
+ fauna            source/fauna
+ flora.oak        source/flora/oak
...
```

Now rename a folder and ask again:

```
mv examples/meadow-W5vAIaN6/source/flora/oak examples/meadow-W5vAIaN6/source/flora/old-oak
python -m worlds ids meadow
```

```
  flora.oak        source/flora/old-oak
```

The folder is called `old-oak`; the node is still `flora.oak`. Rename it back
when you are done.

A world can be found three ways now - by name, by folder or by id8:

```
python -m worlds list                 # W5vAIaN6  meadow  meadow-W5vAIaN6
python -m worlds ids W5vAIaN6
```

## How the code is built

[`worlds/s02_identity.py`](../worlds/s02_identity.py) does not edit step 01.
It appends to the extension points step 01 declared:

- `NAMERS` - a new world's folder gets the `-<id8>` suffix
- `INITIALIZERS` - a new world's descriptor gets its `id`
- `RESOLVERS` - `load("W5vAIaN6")` finds the world by its suffix

## Rule for agents

Resolve, do not hard-code. An agent that writes `examples/meadow-W5vAIaN6/...`
into a plan breaks on the next rename; one that writes `W5vAIaN6` and
`flora.oak` does not.

## What is missing

The world is a pile of folders. Nothing says what depends on what, and nothing
is built from it. Chapter 03 turns the folders into a graph.
