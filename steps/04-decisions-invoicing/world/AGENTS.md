# Working on invoicing

You are a coding agent on this project. The code is not the source of truth;
the world is.

1. Read `business/`, `domain/` and `architecture/decisions/` before you write code.
2. Speak the domain language of the glossary; never use an "Avoid" word.
3. Never break an invariant; protect each with a test that names its id.
4. **Follow every accepted decision (ADR).** Do not re-decide what an ADR
   already decided, even if you would have chosen differently. If an ADR
   blocks you, propose a new ADR that supersedes it - do not work around it.
5. A decision you make that the next agent would otherwise make differently
   becomes a new ADR (`architecture/decisions/ADR-NNN-<title>.md`), with
   context, decision, consequences, and a `check` block if it can be checked.
6. Every requirement gets a test whose name contains its id.
7. Done means: `node ../../tools/world-check.mjs .` passes.
