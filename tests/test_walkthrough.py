"""Walks the tutorial in a temporary copy of the playground.

Run from the repository root:

    python -m unittest discover tests
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
MEADOW = "examples/meadow-W5vAIaN6"


class Walkthrough(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="arvona-"))
        for name in ("arvona.json", "examples", "kits", "tokens", "gates", "policies"):
            src = REPO / name
            (shutil.copytree if src.is_dir() else shutil.copy)(src, self.tmp / name)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_worlds(self, *args, ok=True):
        env = {**os.environ, "PYTHONPATH": str(REPO), "ARVONA_ROOT": str(self.tmp)}
        out = subprocess.run([sys.executable, "-m", "worlds", *args], cwd=self.tmp, env=env,
                             capture_output=True, text=True)
        if ok is not None:
            self.assertEqual(out.returncode == 0, ok, out.stdout + out.stderr)
        return out.stdout

    def node(self, rel):
        return self.tmp / MEADOW / "source" / rel / "node.json"

    def test_01_02_worlds_and_ids(self):
        self.assertIn("W5vAIaN6", self.run_worlds("list"))
        self.assertIn("garden", self.run_worlds("new", "garden"))
        self.assertEqual(self.run_worlds("id8", "meadow").strip(), "W5vAIaN6")
        self.assertIn("flora.oak", self.run_worlds("ids", "W5vAIaN6"))

    def test_03_incremental_build_and_rename(self):
        self.assertIn("built 8, reused 0", self.run_worlds("build", "meadow"))
        self.assertIn("built 0, reused 8", self.run_worlds("build", "meadow"))
        flora = self.tmp / MEADOW / "source" / "flora"
        (flora / "oak").rename(flora / "old-oak")
        out = self.run_worlds("build", "meadow")
        self.assertIn("built 0, reused 8", out)
        self.assertIn("renamed: flora.oak oak -> old-oak", out)

    def test_05_ownership(self):
        self.run_worlds("build", "meadow")
        self.run_worlds("set", "meadow", "flora.fern", "health", "0.95")
        self.assertIn("refused", self.run_worlds("set", "meadow", "flora.fern", "x", "30", ok=False))
        self.run_worlds("build", "meadow")
        raw = json.loads(self.node("flora/fern").read_text())
        raw["props"]["health"] = 0.6
        self.node("flora/fern").write_text(json.dumps(raw))
        self.assertIn("[conflict]", self.run_worlds("build", "meadow", ok=False))

    def test_06_08_tokens_and_gates(self):
        self.run_worlds("build", "meadow")
        self.run_worlds("build", "brook")
        self.run_worlds("tokens")
        self.run_worlds("gate")
        self.run_worlds("set", "meadow", "flora.fern", "health", "0.3")
        self.run_worlds("measure", "meadow")
        self.assertIn("FAIL G3", self.run_worlds("gate", ok=False))

    def test_09_10_maturity_and_grammar(self):
        self.run_worlds("compile", "brook")
        for world in ("meadow", "brook"):
            self.run_worlds("build", world)
        self.run_worlds("gate")
        out = self.run_worlds("maturity")
        self.assertIn("L5 generative  brook", out)
        self.assertIn("L4 governed    meadow", out)

    def test_11_12_agent_and_hub(self):
        out = self.run_worlds("agent", "meadow", "--steps", "8", "--tick")
        self.assertIn("watered", out)
        self.run_worlds("agent", "meadow", "--steps", "2", "--tick", "--policy", f"cmd:{sys.executable} policies/cautious.py")
        self.run_worlds("hub")
        self.assertTrue((self.tmp / "gen" / "hub.html").is_file())


if __name__ == "__main__":
    unittest.main()
