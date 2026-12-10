# brook

The second example world. Nobody placed its plants by hand: it is described
in [`world.grammar`](world.grammar) and compiled into `source/` with

```
python -m worlds compile brook
```

Edit the grammar, not `source/`. The compile keeps what the agent owns (a
plant's health), so tending the brook and redesigning it do not undo each
other.

- `world.json` - the descriptor: who this world is
- `world.grammar` - what the world means
- `source/` - compiled from the grammar; every folder is a node
- `gen/` - what tools generate; safe to delete
