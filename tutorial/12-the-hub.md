# 12 - The hub: every world on one page

**Idea:** a person sees what the agent sees. The overview is generated from
the same files the agent reads - never a second, hand-kept status page.

## Try it

Let both worlds live for a while, run the gates, write the hub:

```
python -m worlds agent meadow --steps 6 --tick
python -m worlds agent brook --steps 6 --tick
python -m worlds gate
python -m worlds hub
```

Open `gen/hub.html`. One card per world:

- the **map** (chapter 03)
- the **maturity level** and what is missing for the next one (chapter 09)
- the **gates** of this world (chapter 08)
- the measured **facts** (chapter 06)
- the last entries of the **agent's journal** (chapter 11)

and one card for what the worlds share: **tokens** with their sources and
**kits** with their users, plus any drift or fork.

You will likely see the brook at L3 with G3 failing: twelve plants dry out
faster than one agent with one watering per step can keep up. That is not a
bug in the hub - it is the hub doing its job. The fix is a decision: more
water per step (`agent.json`), plants closer to water (`world.grammar`), or
a lower threshold (`tokens/core.json`). Each of those is one line in one
file, and the next hub shows whether it worked.

## How the code is built

[`worlds/s12_hub.py`](../worlds/s12_hub.py) calls the functions of chapters
06-09 and reads `gen/map.svg` and `gen/journal.jsonl`. It computes nothing
new. If the hub and the agent ever disagreed, one of them would be reading
something the other does not - so they read the same files.

## Looking back

| # | Chapter | What it gives an agent |
|---|---|---|
| 01 | A world is a folder | a place to start that survives its context window |
| 02 | Stable identity | references that survive renames |
| 03 | The folder is a graph | cheap, incremental looks at the result |
| 04 | The semantic diff | changes in the world's own words |
| 05 | Ownership | a safe write path and a reason to stop |
| 06 | Tokens | numbers it can trust, with their source |
| 07 | Kits | building blocks instead of copies |
| 08 | Gates | one answer to "is it still fine?" |
| 09 | Maturity | a next step when there is nothing else to do |
| 10 | Grammar | a way to say what it wants instead of where |
| 11 | The agent | the loop - and the smallest part of the whole |
| 12 | The hub | a person who sees what it sees |

The agent in chapter 11 is about a hundred lines. Everything else is the
world. That is the lesson of this playground: **an agent is only as good as
the world it works in** - so build the world first.

## Where to go from here

- Replace `policies/cautious.py` with a language model and compare its
  journal with the rule-based one.
- Add a third world from a grammar of your own, and a kit it needs.
- Add a gate for something you broke by accident, so it cannot happen again.
- Give the brook's agent a second action (plant a new reed near the brook)
  and decide in `ownership.json` who may add nodes.
