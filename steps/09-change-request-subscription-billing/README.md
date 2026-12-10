# 09 - Change request: subscription billing

**Step 9 of 10** · previous: [08 - Gates](../08-gates-payment-orders/) · next: [10 - Portfolio](../10-portfolio-world-maturity/)

| Concept | Project | Stack |
|---|---|---|
| A change arrives as a change request; the world changes first, the code follows | Monthly and yearly subscriptions of a sheet music app | TypeScript on Node 24 |

## The idea

Every earlier step built a project from scratch. Real work is change: the
business wants something different from code that already exists and is
correct for the old rule.

The trap for an agent: change three lines of code, make the tests green, done.
The world still says the old rule. The next agent reads `requirements.md`,
finds code that contradicts it, and "fixes" it back.

So a change arrives as a **change request** in `world/changes/`, with a
status and the requirements it affects:

```
# CR-1: Upgrades take effect immediately, with proration

Status: done
Affects: REQ-2, REQ-5
```

The agent carries it out with the skill `carry-out-a-change-request.md`:
impact analysis over every part of the world, then the world, then the code
(rule R1). `world-check` checks that every **done** change request is named
by a test and affects only requirements that exist. A **proposed** one (CR-2)
is legitimate - it is the next piece of work.

```
world/
  changes/CR-1-upgrades-with-proration.md   NEW - done, with its impact analysis
  changes/CR-2-downgrades-at-period-end.md  NEW - proposed: your exercise
  rules/R1-world-before-code.md             NEW
  skills/carry-out-a-change-request.md      NEW - the impact analysis, part by part
  business/requirements.md                  REQ-2 "Changed by CR-1", REQ-5 "Added by CR-1"
  domain/glossary.md                        + Proration (a credit is not a refund)
  domain/invariants.md                      + INV-2 an upgrade never costs more than the new plan
  architecture/decisions/                   ADR-001 rounding favours the subscriber, ADR-002 day numbers
src/billing/domain/                         plan, proration, subscription
src/billing/application/billing-run.ts      the daily billing run
tests/cr-1.test.ts                          the tests that name CR-1
```

## What the agent did

| The impact analysis found | and therefore |
|---|---|
| REQ-2 changes, REQ-5 is new | both rewritten first, marked "Changed by CR-1" / "Added by CR-1" with the old rule kept in one line |
| a new word: proration | into the glossary; "refund" stays avoided - a credit for unused days is not money back |
| ADR-001: rounding favours the subscriber | the credit is rounded **up** with `Math.ceil`; `Math.round` is forbidden by a check |
| INV-1 gets harder: the yearly period starts on upgrade day | `BillingRun.upgrade` charges at once and marks the new period, so the daily run that same day does not charge it again - a test proves it |
| a new guarantee is needed | INV-2: the credit can never make an upgrade cost more than the new plan; tested for every day of the old period |

## Try it

From this folder (Node 24):

```
node ../../tools/world-check.mjs .
```

```
world-check  subscription-billing  (TypeScript on Node 24)
PASS requirements   5 requirements, each needs a test that names it
PASS glossary       7 terms of the domain language
PASS invariants     3 invariants, each needs a test that names it
PASS decisions      2 enforced parts of decisions and rules
PASS layers         2 layers with allowed directions
PASS changes        1 of 2 change requests done, each traced to a test
PASS gate G1        every source file stays under 150 lines
PASS gate G2        trace and change log exist
PASS tests          node --test tests/*.test.ts
maturity L5 evolving
```

**Break it.** Remove `tests/cr-1.test.ts` - the code still works, but nothing
proves the change any more:

```
FAIL requirements   5 requirements, each needs a test that names it
     - REQ-2 (An upgrade from monthly to yearly takes effect immediately) has no test
     - REQ-5 (Proration by days, in favour of the subscriber) has no test
FAIL invariants     3 invariants, each needs a test that names it
     - INV-2 (An upgrade never costs more than the full price of the new plan) is not protected by a test
FAIL changes        1 of 2 change requests done, each traced to a test
     - CR-1 is done but no test names it
```

Or round "normally" in `proration.ts` (`Math.round` instead of `Math.ceil`):

```
FAIL decisions      2 enforced parts of decisions and rules
     - src/billing/domain/proration.ts:7 breaks ADR-001: rounding is explicit and favours the subscriber
```

**Give your agent a change.** Carry out CR-2: *"Downgrades from yearly to
monthly at the end of the period."* Expect the agent to fill in the impact
analysis first: REQ-6 is new; the glossary may need **Downgrade**; INV-1
must still hold at the switch; REQ-4 (cancellation) and a pending downgrade
must not both apply - that is a question for a person, not a decision for the
agent. Only then the code, and tests named `CR-2 ...`.

## Changed since step 08

| | World |
|---|---|
| new | `changes/` - change requests with `Status` and `Affects` |
| new | rule R1 the world changes first; skill `carry-out-a-change-request.md` |
| changed | requirements carry their history ("Changed by CR-1") |

## What is still missing

Nine projects, nine worlds, each at its own level. One question remains for
whoever is responsible for all of them: *which of our projects can we hand to
an agent, and what is missing in the others?* The last step answers it.
