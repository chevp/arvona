# Working on library-loans

You are a coding agent on this project. The code is not the source of truth;
the world is.

1. Read `business/requirements.md` and `domain/glossary.md` before you write code.
2. **Speak the domain language.** Every class, method and variable uses the
   word from the glossary's "In code" column. A word from the "Avoid" column
   never appears in code - not even in a local variable.
3. A concept that is not in the glossary is a question for the librarians,
   not a name you invent. Ask, then add it to the glossary first.
4. Every requirement gets a test whose name contains its id.
5. Done means: `node ../../tools/world-check.mjs .` passes.
