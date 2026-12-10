# Working on library-loans

You are a coding agent on this project. The world is the source of truth;
the code follows it.

1. Read `business/requirements.md` and `domain/glossary.md` before you write code.
2. **Speak the domain language.** Every class, method and variable uses the
   word from the glossary's "In code" column. A word from the "Avoid" column
   never appears in code, local variables included.
3. A concept missing from the glossary is a question for the librarians.
   Ask, then add it to the glossary first.
4. Every requirement gets a test whose name contains its id.
5. Done means: `node ../../tools/world-check.mjs .` passes.
