# CLAUDE.md - Arvona

Arvona is a tutorial playground: worlds for agents, built step by step. This
repo is itself meant to be a good world for an agent - follow its rules.

## Rules

1. **Chapters stay true.** Every chapter has a git tag `step-NN`. A change to
   chapter N's behaviour updates `tutorial/NN-*.md` in the same commit; text
   and code never disagree. Outputs quoted in a chapter are real outputs.
2. **A new idea is a new module.** `worlds/sNN_<name>.py` registers its
   commands (`cli.command`) and hooks (`s01_world.NAMERS/INITIALIZERS/RESOLVERS`,
   `s03_graph.PROP_RESOLVERS/AFTER_BUILD`). Edit an earlier module only when
   no extension point fits, and say so in the chapter.
3. **Standard library only**, Python 3.10+, Windows, macOS and Linux. Files
   are written with LF (`s01_world.write_text`).
4. **Source vs generated.** `source/`, `data/`, `world.json`, `world.grammar`,
   `ownership.json`, `agent.json` are checked in. `gen/` and `gates/results/`
   are generated and ignored.
5. **Refer by id.** Worlds by id8 (`W5vAIaN6`), nodes by their `.id`
   (`flora.oak`), never by folder path.
6. **Tests walk the tutorial.** `python -m unittest discover tests` must pass
   before a commit.

## Commands

```
python -m worlds --help
python -m unittest discover tests
```
