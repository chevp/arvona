# 03 - The folder is a graph

**Idea:** the folder tree already is a dependency graph. Build it
incrementally: re-make only what changed, reuse the rest.

An agent works in short loops: change something, look at the result, decide
again. If every look costs a full rebuild, the loop gets slow and the agent
starts guessing instead of looking. An incremental build keeps looking cheap.

## The graph

- every folder under `source/` is a node, with the id from chapter 02
- a folder depends on its children: `flora` changes when `flora.oak` changes
- a node's **hash** covers its kind, its props and its children's hashes -
  but **not its folder name**

That last point joins chapters 02 and 03: renaming a folder changes no hash,
so a rename costs no rebuild.

## Try it

```
python -m worlds build meadow --dry-run    # show the graph, write nothing
python -m worlds build meadow              # built 8, reused 0
python -m worlds build meadow              # built 0, reused 8
```

Move the oak (`"y": 28` to `"y": 30` in `source/flora/oak/node.json`) and
build again:

```
built 2, reused 6, dropped 0
  built  flora
  built  flora.oak
```

Only the oak and its parent group are re-made. Now rename the folder
`flora/oak` to `flora/old-oak`:

```
built 0, reused 8, dropped 0
```

Nothing to do: same id, same hash. Put both back when you are done.

## What the build writes

```
gen/
  out/<id>.json     one file per node: kind, props, children
  state.json        the hash of every node at the last build
  snapshot.json     every node's kind, name and props at the last build
  map.svg           the map - open it in a browser
```

`gen/` is generated and ignored by git. Deleting it costs one full rebuild,
nothing else. That is the line between **source** (what people decided) and
**generated** (what a tool can make again): an agent may freely throw away
the second, never the first.

## How the code is built

[`worlds/s03_graph.py`](../worlds/s03_graph.py) declares two new extension
points:

- `PROP_RESOLVERS` - change a node's props before it is hashed (chapter 07
  uses it for kits)
- `AFTER_BUILD` - react to a finished build. The map is the first hook:
  `render_map` is just a function in that list.

`snapshot.json` looks unused so far. Chapter 04 compares two of them.

## What is missing

The build says *that* something changed (`built 2`), not *what*. An agent
that wants to react to "the oak moved" cannot read that from a hash.
Chapter 04 adds a semantic diff.
