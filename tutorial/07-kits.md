# 07 - Kits: shared building blocks

**Idea:** what more than one world needs is built once, given a name and
used by reference. A copy is a fork, and forks are reported.

The fastest way for an agent to make a second world is to copy the first.
The copies then drift: one oak grows to radius 3.5, the other stays at 3, and
nobody can say which is right. A kit is the shared, named original.

## A kit

[`kits/kits.json`](../kits/kits.json) is the registry. Every kit has:

| Field | Meaning |
|---|---|
| `file` | where its templates live |
| `layer` | `primitive` (raw parameters), `component` (a domain building block) or `grammar` (chapter 10) |
| `owner` | who decides about it |
| `status` | `draft`, `canonical` or `superseded` |

[`kits/flora.json`](../kits/flora.json) holds the templates:

```json
"oak": { "kind": "plant", "props": { "species": "oak", "r": 3.5, "health": 1.0 } }
```

A node now names its kit and keeps only what is its own:

```json
{ "kit": "flora/oak", "props": { "x": 38, "y": 28, "health": 0.9 } }
```

The kit's props come first and the node's own props win. The node inherits
its `kind`, too.

## Try it

```
python -m worlds kits
```

```
flora      component  canonical  4 templates, used by 3 nodes
fauna      component  draft      2 templates, used by 1 nodes
```

Make a fork - copy `kits/flora.json` into `examples/meadow-W5vAIaN6/kits/` -
and ask again:

```
[fork] W5vAIaN6: kits/flora.json copies kit 'flora'
```

`kits` exits with 1 while a fork exists. Delete the copy when you are done.

## Rules for kits

1. **Do not copy a canonical kit.** Use it by reference, or change the kit.
2. **Kits stay where they were born.** Moving a kit file breaks every
   reference; `kits.json` gives it a name instead, so nobody has to know the
   path.
3. **A kit becomes canonical** once it has an owner, documentation and a
   gate that protects it (chapter 08).

## How the code is built

[`worlds/s07_kits.py`](../worlds/s07_kits.py) plugs into the `PROP_RESOLVERS`
extension point of chapter 03. The build itself did not change: a kit is
resolved before hashing, so a change to a kit template rebuilds exactly the
nodes that use it.

Chapter 05 needed one small edit: it read a node's `kind` from `node.json`,
and with kits the kind can come from the kit. It now asks the graph
(`kind_of`). An extension point does not save every edit - but it makes the
edits small and visible.

## What is missing

The meadow has rules now - ownership, tokens, kits - but nothing enforces
them all together, and nothing stops a fixed problem from coming back.
Chapter 08 adds gates.
