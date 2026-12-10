# 01 - A world is a folder

**Idea:** everything an agent needs to work in a world is on disk, in one
folder. Nothing lives only in a chat, a database or someone's head.

An agent forgets. Its context window ends, its session is closed, the next
agent starts from zero. A world that keeps its knowledge in files survives all
of that: the next agent reads the folder and knows where it is.

## The shape of a world

```
examples/meadow/
  world.json      the descriptor: who this world is
  README.md       for people (and for agents that read like people)
  source/         what people author
  gen/            what tools generate (ignored by git, safe to delete)
```

Inside `source/`, every folder is a thing in the world. A folder with a
`node.json` describes it:

```json
{ "kind": "plant", "props": { "species": "oak", "x": 38, "y": 28, "health": 0.9 } }
```

A folder without `node.json` (`flora/`, `fauna/`) only groups its children.

## Try it

```
python -m worlds list
python -m worlds new garden
python -m worlds list
```

```
garden                           garden           garden
meadow                           meadow           meadow
```

The three columns are id, name and folder. For now all three are the same.

`new` creates the folder, the descriptor and a README. Delete
`examples/garden` again when you are done.

## How the code is built

[`worlds/cli.py`](../worlds/cli.py) is a command registry. Each step module
registers its commands with `@command(...)`, and `python -m worlds` imports
every module of the package. So a new step is a new file:
[`worlds/s01_world.py`](../worlds/s01_world.py) is this chapter.

`s01_world.py` also has three empty lists: `RESOLVERS`, `NAMERS` and
`INITIALIZERS`. Later steps append to them instead of editing this file. That
is the first rule of a world that grows: **extend through declared extension
points, so earlier steps stay true.**

## What is missing

The folder name is the only identity a thing has. Rename `flora/oak` to
`flora/old-oak` and every reference to it breaks. Chapter 02 fixes that.
