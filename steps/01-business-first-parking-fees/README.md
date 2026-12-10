# 01 - Business first: parking fees

**Step 1 of 10** · next: [02 - Domain language: library loans](../02-domain-language-library-loans/)

| Concept | Project | Stack |
|---|---|---|
| The business requirement is the source, not the prompt | Parking fees of a city garage | TypeScript |

## The idea

Ask a coding agent "write a parking fee calculator" and it will write one.
It will also invent the rules: an hourly rate, a rounding mode, maybe a
grace period. Every invented rule is a guess, and the code looks just as
confident where it guessed as where it knew.

The first part of a world for a coding agent is therefore not code and not
a prompt. It is the **business requirement**, written down with ids and
acceptance criteria, in a place the agent reads before it writes:

```
world/
  AGENTS.md                    how to work here - the agent's entry point
  project.json                 name, stack, how to run the tests
  business/requirements.md     REQ-1 .. REQ-4, with acceptance criteria
src/fee.ts                     the code - a side effect
tests/fee.test.ts              one test per requirement, named by its id
TRACE.md                       which requirement made which line necessary
CLAUDE.md                      points Claude Code at world/AGENTS.md
```

## What the agent did

The prompt was one sentence: *"Implement world/business/requirements.md."*

| The agent read | and therefore |
|---|---|
| REQ-2: "every **started** hour, counted from entry" | rounds up with `Math.ceil`, not to the nearest hour |
| REQ-3: "each further started 24-hour period is charged again" | splits the stay into full days and a rest, instead of capping the whole stay at 18.00 |
| "a cent too much is a complaint" | computes in integer Rappen, never in floating-point francs |
| AGENTS.md rule 3 | names every test after the requirement it proves |

None of these decisions is in the prompt. All of them are in the world. The
code in `src/fee.ts` is short, and that is the point: once the requirement
is clear, the code is the easy part.

## Try it

From this folder (Node 24):

```
node ../../tools/world-check.mjs .
```

```
world-check  parking-fees  (TypeScript on Node 24)
PASS requirements   4 requirements, each needs a test that names it
PASS tests          node --test tests/*.test.ts
maturity L1 required  -  next: a glossary the code follows; invariants, each protected by a test
```

**Break it.** Delete the test `REQ-3 a day costs at most CHF 18.00` and check
again: `FAIL requirements - REQ-3 (A day costs at most CHF 18.00) has no
test`. A requirement without a test is a requirement nobody can prove.

**Give your agent a change.** Add to `requirements.md`:

```
## REQ-5: Sundays cost half

- Given a car leaves on a Sunday
- Then every fee under REQ-2 and REQ-3 is halved
```

Ask your coding agent to implement it. `world-check` stays red until REQ-5
has a test - and if your agent asks "halved and rounded how?", the world is
doing its job: the requirement is incomplete, and the agent noticed instead
of guessing.

## What is still missing

The requirement says *what*, but not in which words. The next project shows
what happens when the code speaks a different language than the business.
