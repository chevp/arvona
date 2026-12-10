# Working on clinic-appointments

You are a coding agent on this project. The world is the source of truth;
the code follows it.

1. Read `business/`, `domain/` and `architecture/` before you write code.
2. Speak the domain language of the glossary; never use an "Avoid" word.
3. Never break an invariant; protect each with a test that names its id.
4. Follow every accepted ADR; to change one, supersede it with a new ADR.
5. **Every file belongs to exactly one layer of `architecture/layers.json`,
   and uses only the layers its layer may use.** Before you add an import,
   check the direction. If the dependency points the wrong way, the code is
   in the wrong layer - move the code.
6. Every requirement gets a test whose name contains its id.
7. Done means: `node ../../tools/world-check.mjs .` passes.
