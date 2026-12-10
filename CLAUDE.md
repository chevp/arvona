# CLAUDE.md - Arvona

Arvona is a public tutorial: ten numbered projects in `steps/`, each a
different business and stack, each with a `world/` folder. The shared
checker is `tools/world-check.mjs` (Node, no dependencies).

## Working in a step

Each step has its own `CLAUDE.md` that loads its `world/AGENTS.md`. Open the
step folder and follow its world; it is the source of truth for that project.

## Working on the tutorial itself

- A step adds exactly one concept and keeps the README parts of the other
  steps: The idea, What the agent did, Try it, Break it, Give your agent a
  change, Changed since step N-1, What is still missing.
- Output shown under *Try it* and *Break it* is real output of a run, not
  written by hand. Rerun and paste after a change.
- A change to `tools/world-check.mjs` is checked against every step:
  `node tools/world-check.mjs --portfolio steps` (add nothing, all green).
- Public repo: no internal names, paths, hosts or personal data.
- Stack-native tests only, no package downloads (Node built-in test runner,
  plain `javac`, `dotnet run`, `cargo test`, `unittest`).
