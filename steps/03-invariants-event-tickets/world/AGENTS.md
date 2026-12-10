# Working on event-tickets

You are a coding agent on this project. The code is not the source of truth;
the world is.

1. Read `business/requirements.md`, `domain/glossary.md` and
   `domain/invariants.md` before you write code.
2. Speak the domain language of the glossary; never use an "Avoid" word.
3. **Invariants are never broken - not even for a moment, not by any
   sequence of actions.** Every operation that changes state checks them
   before it returns. If a requirement seems to need breaking one, stop and
   ask: the requirement or the invariant is wrong.
4. Every invariant gets a test that names its id and runs many random
   sequences of operations, not one example.
5. Every requirement gets a test whose name contains its id.
6. Done means: `node ../../tools/world-check.mjs .` passes.
