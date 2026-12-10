# Working on insurance-claims

You are a coding agent on the claims assessment of a household insurer.
Wrong code here means a family gets too little money after a fire, or the
insurer pays what it does not owe. The code is a side effect; the world
below is what you work from.

## Before you start

1. Read `business/requirements.md` - what the claims department needs.
2. Read `domain/glossary.md` and `domain/invariants.md` - the language and
   what is always true. Note: in this domain an **assessor** is a human
   expert. You are not an assessor, and nothing in the code is called "agent".
3. Read `architecture/` - layers and decisions.
4. Read `rules/` - what must hold. Each rule has an id; cite it when you
   follow it or when it stops you.
5. Find the skill for your task in `skills/` and follow it step by step.

## How a change goes

1. Restate the change in the words of the glossary. If you cannot, ask.
2. Find the requirement (REQ) it belongs to, or write the new requirement
   first and show it to a person before you code.
3. Change the domain first, then the application layer.
4. Add or change the tests; every REQ and INV id is named by a test.
5. Update `TRACE.md`.
6. Run `node ../../tools/world-check.mjs .` - done means it passes.

## You decide alone

- names inside the glossary, structure inside a layer, test design
- refactorings that keep every check green

## You ask first (rule R3)

- any figure of the tariff: deductible, limits, depreciation rates
- which perils are covered
- anything a policyholder will read

## Skills

| Task | Skill |
|---|---|
| understand or change how a claim is assessed | `skills/assess-a-claim.md` |
| cover a new peril | `skills/add-a-peril.md` |
