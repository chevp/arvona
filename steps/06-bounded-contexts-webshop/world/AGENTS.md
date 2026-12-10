# Working on webshop

You are a coding agent on this project. The code is not the source of truth;
the world is.

1. Read `business/`, `domain/` and `architecture/` before you write code.
2. Speak the language **of the context you are working in** (`domain/glossary.md`
   has one table per context); never use an "Avoid" word.
3. Never break an invariant; protect each with a test that names its id.
4. Follow every accepted ADR; supersede it with a new ADR instead of working around it.
5. **Stay inside one bounded context per change** (`architecture/contexts.json`).
   Another context is reached only through its `api.ts`. Never import its
   internals and never reuse its types inside your context: translate at the
   border.
6. A change that needs two contexts is two changes: first the API of the
   providing context, then its use in the consuming one.
7. Every requirement gets a test whose name contains its id.
8. Done means: `node ../../tools/world-check.mjs .` passes.
