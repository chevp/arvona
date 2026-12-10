# 04 - The semantic diff

**Idea:** say *what* changed, in the world's own words - not "a hash
changed".

A hash tells a build tool what to rebuild. An agent needs more: "the fern got
weaker" calls for a different reaction than "the deer left". Comparing two
snapshots node by node and property by property gives exactly four kinds of
change:

| Change | Example |
|---|---|
| added | `added: plant flora.rose` |
| removed | `removed: creature fauna.deer` |
| renamed | `renamed: flora.oak oak -> old-oak` |
| changed | `changed: flora.fern.health 0.7 -> 0.5` |

Without stable ids (chapter 02) the rename would show up as `removed:
flora.oak` plus `added: flora.old-oak`, and every memory of the oak would be
lost.

## Try it

Start from a clean build, then make four changes at once:

```
python -m worlds build meadow
```

- add `source/flora/rose/node.json`:
  `{ "kind": "plant", "props": { "species": "rose", "x": 50, "y": 20, "health": 1.0 } }`
- set the fern's `health` to `0.5`
- rename `flora/oak` to `flora/old-oak`
- delete `fauna/deer`

Ask what changed, without building:

```
python -m worlds diff meadow
```

```
added: plant flora.rose
removed: creature fauna.deer
changed: flora.fern.health 0.7 -> 0.5
renamed: flora.oak oak -> old-oak
```

`build` prints the same lines with a `[diff]` prefix and appends them to
`gen/history.jsonl`: the world now remembers how it got where it is. Undo the
four changes when you are done (`git checkout -- examples` and delete the
rose).

## How the code is built

[`worlds/s04_diff.py`](../worlds/s04_diff.py) is one pure function, `diff`,
and one after-build hook. The hook is inserted at the **front** of
`AFTER_BUILD`, so every later hook finds `result["changes"]` ready.

Several changes are listed one by one, never merged into "the file changed".
That is what makes the next chapter possible: deciding per property who may
change it.

## What is missing

Anybody can change anything. A person tunes the fern's health by hand while
the agent is also looking after it - and nobody notices that two hands are on
the same value. Chapter 05 adds ownership.
