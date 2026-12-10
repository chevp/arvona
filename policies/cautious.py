"""An example policy program for `python -m worlds agent <world> --policy cmd:...`.

The world sends one JSON object on stdin:

    {"observation": {...}, "allowed": ["water", "rest", "stop"], "goal": "..."}

and expects one JSON action on the last line of stdout:

    {"action": "water", "target": "flora.fern", "reason": "..."}

This one is deliberately simple and cautious: it waters only when a gate
fails and stops on anything it does not understand. Replace the body of
`decide` with a call to a language model - send it the observation, the
allowed actions and the goal, and ask for exactly this JSON. The world checks
the answer against agent.json and the ownership contract before it acts, so
a wrong answer is refused, not executed.
"""

import json
import sys


def decide(request: dict) -> dict:
    obs = request["observation"]
    if obs["conflicts"]:
        return {"action": "stop", "reason": "conflict - a person decides"}
    if not obs["failing"]:
        return {"action": "rest", "reason": "nothing fails"}
    if all(f["fact"] == "min_health" for f in obs["failing"]):
        target = min(obs["plants"], key=obs["plants"].get)
        return {"action": "water", "target": target, "reason": f"{target} is the weakest plant"}
    return {"action": "stop", "reason": "a gate fails that I do not understand"}


if __name__ == "__main__":
    print(json.dumps(decide(json.load(sys.stdin))))
