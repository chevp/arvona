# 11 - An agent lives in the world

**Idea:** the agent is the smallest part. It observes through the world's
tools, decides with a policy, acts through the world's write path and writes
down why. Everything that makes it safe was built in chapters 01-10.

## Time passes

A world an agent tends must change on its own, otherwise there is nothing to
tend. `tick` is the world's physics:

- a plant loses health every tick - 0.04 near water, 0.12 far from it
- a creature moves by its `speed` in a seeded direction, never into water

The world writes these changes as the actor `world`, through `set_prop`, so
ownership (chapter 05) holds for physics too.

```
python -m worlds tick meadow -n 3
```

## The loop

```
observe  ->  decide  ->  act  ->  journal
```

| Part | Uses | Chapter |
|---|---|---|
| observe | build, measure, gates, maturity | 03, 06, 08, 09 |
| decide | a policy: the built-in rules, or any program | here |
| act | `set_prop` as `agent`, only actions in `agent.json` | 05 |
| journal | `gen/journal.jsonl`: level, failing gates, action, reason, outcome | here |

The world tells the agent what it may do in
[`agent.json`](../examples/meadow-W5vAIaN6/agent.json) and, for people and
language models, in [`AGENT.md`](../examples/meadow-W5vAIaN6/AGENT.md):

```json
{
  "goal": "keep every plant of the meadow healthy without touching its design",
  "actions": ["water", "rest", "stop"],
  "remedies": { "min_health": "water" },
  "water_amount": 0.3
}
```

`remedies` connects a failing measured gate (chapter 08) with the action
that helps.

## Try it

```
python -m worlds agent meadow --steps 10 --tick
```

```
 1 L4 failing -      water    watered flora.fern: 0.58 -> 0.88
   because flora.fern is close to the minimum (0.58)
 2 L4 failing -      rest     rest
   because every gate is green
 ...
 7 L3 failing G3     water    watered flora.fern: 0.46 -> 0.76
   because gate G3 fails: min_health = 0.46, needs >= 0.5 (token plant.health.min)
 8 L4 failing -      water    watered flora.oak: 0.54 -> 0.84
```

Time wears the meadow down, the gate catches it, the agent repairs it, the
ladder climbs back to L4. Every line says *why*.

Now be the person who interferes: set the oak's `health` to `0.2` by hand in
its `node.json` and run the agent again.

```
 1 L3 failing G3,G4  stop     stop
   because ownership conflict on flora.oak.health; a person decides
```

The agent does not "fix" a conflict by overwriting someone. It stops, exits
with 1 and leaves the decision to a person. Restore the meadow with
`git checkout -- examples` when you are done.

## Bring your own policy

The built-in policy is a few rules. Any program can replace it:

```
python -m worlds agent meadow --steps 4 --tick --policy "cmd:python policies/cautious.py"
```

The program gets the observation, the allowed actions and the goal as JSON
on stdin and answers with one action:

```json
{ "action": "water", "target": "flora.fern", "reason": "flora.fern is the weakest plant" }
```

[`policies/cautious.py`](../policies/cautious.py) is a template. Replace its
`decide` with a call to a language model and you have an LLM agent - and it
is exactly as safe as the rule-based one. An action outside `agent.json` is
refused; a write to a property the agent does not own is refused. **The
world constrains the agent, not the other way round.**

## How the code is built

[`worlds/s11_agent.py`](../worlds/s11_agent.py) imports chapters 03, 05, 06,
08 and 09 and adds nothing to them. The agent is ~100 lines because the
world already answers every question it has.

## What is missing

Two worlds, many commands, a journal per world. A person who wants to see
how everything is doing has to run five commands per world. Chapter 12 puts
it on one page.
