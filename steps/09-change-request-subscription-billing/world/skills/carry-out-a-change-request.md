# Skill: carry out a change request

1. **Read the change request** in `world/changes/CR-n-*.md`. Restate it in
   one sentence in the words of the glossary.
2. **Impact analysis** - go through the world, part by part, and write the
   result into the change request:
   - requirements: which REQ changes, which is new?
   - glossary: is there a new word? does a word change its meaning?
   - invariants: does one change, is one new, does one get harder to keep?
   - decisions: does an ADR apply (rounding, days)? does one need to change?
   - architecture: which layer, which files?
   - tests and trace: which tests change, which are new?
3. **Stop if an invariant would break**, and ask. Otherwise:
4. **Change the world** (rule R1): requirements (mark "Changed by CR-n"),
   glossary, invariants, ADRs.
5. **Change the code**, domain first.
6. **Tests** name the change request (`CR-1 ...`) and the REQ/INV they prove.
7. **Trace**: add the CR to `TRACE.md`.
8. Set `Status: done` in the change request; run `world-check`.
