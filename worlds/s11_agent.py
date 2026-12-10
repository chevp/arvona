"""Step 11 - an agent lives in the world.

The world gets physics (``tick``: plants dry out, creatures roam) and an agent
that tends it in a loop: observe, decide, act, write it down. The agent sees
the world only through what earlier steps built - the build, the gates, the
maturity scan - and changes it only through ``set_prop``, so ownership still
holds. The policy that decides is pluggable: the built-in rules, or any
command (for example one that asks an LLM) that reads the observation as JSON
and answers with one action. The world checks every answer against
``agent.json`` before it acts.
"""

from __future__ import annotations

import json
import math
import os
import random
import shlex
import subprocess
import time

from worlds import s01_world as w
from worlds import s03_graph as graph
from worlds import s05_ownership as own
from worlds import s06_tokens as tok
from worlds import s08_gates as gates
from worlds import s09_maturity as maturity
from worlds.cli import command

DEFAULT_AGENT = {
    "goal": "keep every gate green",
    "actions": ["water", "rest", "stop"],
    "remedies": {"min_health": "water"},
    "water_amount": 0.3,
}


def agent_config(world: w.World) -> dict:
    return {**DEFAULT_AGENT, **w.read_json(world.path / "agent.json", {})}


# --- the world's own rules ---------------------------------------------------

def tick(world: w.World) -> list[str]:
    """One unit of time: plants lose health (less near water), creatures roam."""
    clock_file = world.gen / "clock.json"
    clock = w.read_json(clock_file, {"t": 0})["t"] + 1
    nodes = graph.read_nodes(world)
    waters = [n["props"] for n in nodes.values() if n["kind"] == "water"]
    size = world.descriptor.get("size", [100, 80])
    rng = random.Random(f"{world.id}:tick:{clock}")
    events = []
    for nid, node in sorted(nodes.items()):
        p = node["props"]
        if node["kind"] == "plant" and "health" in p:
            near = any(math.dist((p["x"], p["y"]), (o["x"], o["y"])) <= o["r"] + 8 for o in waters)
            health = round(max(0.0, p["health"] - (0.04 if near else 0.12)), 2)
            own.set_prop(world, "world", nid, "health", health)
            events.append(f"{nid} health {p['health']} -> {health}")
        elif node["kind"] == "creature" and "x" in p:
            speed = p.get("speed", 2)
            for _ in range(10):
                a = rng.uniform(0, 2 * math.pi)
                x = max(2, min(size[0] - 2, round(p["x"] + speed * math.cos(a))))
                y = max(2, min(size[1] - 2, round(p["y"] + speed * math.sin(a))))
                if all(math.dist((x, y), (o["x"], o["y"])) > o["r"] + 1 for o in waters):
                    break
            own.set_prop(world, "world", nid, "x", x)
            own.set_prop(world, "world", nid, "y", y)
            events.append(f"{nid} moves to {x},{y}")
    w.write_json(clock_file, {"t": clock})
    return events


# --- observe, decide, act ----------------------------------------------------

def observe(world: w.World) -> dict:
    """Everything the agent may know, built from earlier steps only.

    Observing is not free of side effects, but its effects are bookkeeping:
    a build (``gen/``), fresh facts (``data/facts.json``) and gate results.
    """
    result = graph.build(world)
    tok.measure(world)
    results = [r for r in gates.run(world.id) if r["world"] in (world.id, "*")]
    lvl, missing = maturity.level(world)
    plants = {nid: n["props"].get("health") for nid, n in result["nodes"].items() if n["kind"] == "plant"}
    return {
        "world": world.id,
        "goal": agent_config(world)["goal"],
        "conflicts": [f"{c['id']}.{c['prop']}" for c in result.get("conflicts", [])],
        "failing": [
            {"gate": r["gate"], "detail": r["detail"], "fact": _gate_fact(r["gate"])}
            for r in results if r["status"] == "fail"
        ],
        "maturity": {"level": lvl, "missing": missing},
        "plants": plants,
    }


def _gate_fact(gate_id: str) -> str | None:
    for gate in gates.gates():
        if gate["id"] == gate_id and gate["kind"] == "measured":
            return gate["check"]["fact"]
    return None


def rules_policy(obs: dict, config: dict) -> dict:
    """The built-in policy: a short list of rules, first match wins."""
    if obs["conflicts"]:
        return {"action": "stop", "reason": "ownership conflict on " + ", ".join(obs["conflicts"]) + "; a person decides"}
    for fail in obs["failing"]:
        remedy = config["remedies"].get(fail["fact"] or "")
        if remedy:
            return {"action": remedy, "reason": f"gate {fail['gate']} fails: {fail['detail']}"}
    if obs["failing"]:
        return {"action": "stop", "reason": f"gate {obs['failing'][0]['gate']} fails and I know no remedy"}
    weakest = min(obs["plants"].items(), key=lambda kv: kv[1], default=(None, 1.0))
    if weakest[0] and weakest[1] < tok.token("plant.health.min", 0.5) + 0.15:
        return {"action": "water", "reason": f"{weakest[0]} is close to the minimum ({weakest[1]})"}
    return {"action": "rest", "reason": "every gate is green"}


def command_policy(cmd: str):
    """Any program as a policy: observation JSON on stdin, one action JSON on stdout."""

    def policy(obs: dict, config: dict) -> dict:
        payload = json.dumps({"observation": obs, "allowed": config["actions"], "goal": config["goal"]})
        args = cmd if os.name == "nt" else shlex.split(cmd)  # Windows parses its own command line
        out = subprocess.run(args, input=payload, capture_output=True, text=True, timeout=120)
        if out.returncode != 0:
            return {"action": "stop", "reason": f"policy failed: {out.stderr.strip()[:200]}"}
        try:
            return json.loads(out.stdout.strip().splitlines()[-1])
        except (json.JSONDecodeError, IndexError):
            return {"action": "stop", "reason": f"policy answered no JSON: {out.stdout.strip()[:200]}"}

    return policy


def act(world: w.World, decision: dict, config: dict) -> str:
    action = decision.get("action")
    if action not in config["actions"]:
        return f"refused: '{action}' is not an allowed action of this world"
    if action == "water":
        plants = {nid: n["props"]["health"] for nid, n in graph.read_nodes(world).items()
                  if n["kind"] == "plant" and "health" in n["props"]}
        nid = decision.get("target") or min(plants, key=plants.get)
        if nid not in plants:
            return f"refused: no plant '{nid}'"
        new = round(min(tok.token("plant.health.max", 1.0), plants[nid] + config["water_amount"]), 2)
        try:
            own.set_prop(world, "agent", nid, "health", new)
        except PermissionError as err:
            return f"refused: {err}"
        return f"watered {nid}: {plants[nid]} -> {new}"
    return action  # rest, stop


def step(world: w.World, policy) -> dict:
    config = agent_config(world)
    obs = observe(world)
    decision = policy(obs, config)
    outcome = act(world, decision, config)
    entry = {
        "at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "level": obs["maturity"]["level"],
        "failing": [f["gate"] for f in obs["failing"]],
        "action": decision.get("action"),
        "reason": decision.get("reason", ""),
        "outcome": outcome,
    }
    with open(world.gen / "journal.jsonl", "a", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(entry) + "\n")
    return entry


# --- commands ----------------------------------------------------------------

def _tick_args(p):
    p.add_argument("world")
    p.add_argument("-n", type=int, default=1, help="how many ticks")


@command("tick", "let time pass in a world", _tick_args)
def cmd_tick(ns) -> int:
    world = w.load(ns.world)
    for _ in range(ns.n):
        for line in tick(world):
            print(line)
    return 0


def _agent_args(p):
    p.add_argument("world")
    p.add_argument("--steps", type=int, default=5)
    p.add_argument("--tick", action="store_true", help="let one unit of time pass before every step")
    p.add_argument("--policy", default="rules", help="'rules' or 'cmd:<program>' (gets JSON on stdin)")


@command("agent", "run the agent loop: observe, decide, act, journal", _agent_args)
def cmd_agent(ns) -> int:
    world = w.load(ns.world)
    policy = rules_policy if ns.policy == "rules" else command_policy(ns.policy.removeprefix("cmd:"))
    for i in range(1, ns.steps + 1):
        if ns.tick:
            tick(world)
        entry = step(world, policy)
        failing = ",".join(entry["failing"]) or "-"
        print(f"{i:2} L{entry['level']} failing {failing:6} {entry['action']:8} {entry['outcome']}")
        print(f"   because {entry['reason']}")
        if entry["action"] == "stop":
            return 1
    return 0
