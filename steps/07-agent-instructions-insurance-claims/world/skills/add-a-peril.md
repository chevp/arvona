# Skill: cover a new peril

When product management decides to cover a new peril (for example storm):

1. Get the decision in writing: which peril, from when, which exclusions.
   Without it, stop (rule R3).
2. Add the requirement to `business/requirements.md` (REQ-1 lists the covered
   perils) and the peril to the glossary if it is a new word.
3. Add the peril to `COVERED_PERILS` in `src/claims/domain/tariff.py`, with the
   date of the decision in the comment.
4. Add a test that a claim for the new peril is assessed, and keep the test
   that an uncovered peril is declined.
5. Update `TRACE.md`. Run `world-check`.
