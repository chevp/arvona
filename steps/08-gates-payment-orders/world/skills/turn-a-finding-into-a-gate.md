# Skill: turn a finding into a gate

When an incident, an audit or a review finds a problem that must not come
back:

1. Write down the finding in one sentence, in the words of the glossary
   ("a payment order was executed twice").
2. Decide where it belongs:
   - a single line pattern that is always wrong -> a `check` block in a rule or ADR
   - a property of the behaviour -> a fitness function `FIT-n` in the tests
     (many random or repeated operations, not one example)
   - a size or a file that must exist -> a `max-lines` or `require` gate
3. Make the gate fail on the old, broken behaviour first. A gate that never
   failed has not been shown to work.
4. Fix the code until the gate passes.
5. Add the gate to `gates.json` with a title a person understands.
