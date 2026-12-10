# 10 - Portfolio: world maturity

**Step 10 of 10** · previous: [09 - Change request](../09-change-request-subscription-billing/) · back to the [overview](../../README.md)

| Concept | Project | Stack |
|---|---|---|
| The maturity of every world decides how much an agent may do alone | The weekly portfolio report of an engineering lead | TypeScript on Node 24 |

## The idea

Nine projects, nine worlds, each at its own level. Whoever is responsible
for all of them has one question every week: **which projects may an agent
change on its own, and what is missing in the others?**

The answer is not a feeling. It follows from the world:

| Level | Name | The world has |
|---|---|---|
| L0 | code only | nothing an agent can read |
| L1 | required | requirements, each with a test, tests green |
| L2 | domain-backed | + a glossary the code follows, invariants with tests |
| L3 | architected | + decisions and layers or bounded contexts the code keeps |
| L4 | governed | + AGENTS.md, rules, skills, gates, all green |
| L5 | evolving | + a change request, done and traced |

The lead's **delegation policy** (ADR-001) turns the level into how the work
is organised: *agent alone* from L4, *agent with review* at L2-L3, *agent
pairs with a person* at L1, *no agent* at L0 - and *fix the world first* for
every project with a finding, whatever its level (INV-1).

This project is itself a world, at L5. It reads the other worlds only
through `world-check` (ADR-002), so the report can never say green where the
checker says red.

```
world/
  business/requirements.md                REQ-1 rows, REQ-2 delegation, REQ-3 page and table, REQ-4 next rung (CR-1)
  domain/glossary.md                      portfolio, world, maturity level, rung, finding, delegation
  architecture/decisions/ADR-001          the one delegation policy - thresholds only in the domain
  architecture/decisions/ADR-002          worlds are read only through world-check
  rules/R1-the-report-does-not-judge-people.md
  skills/read-the-portfolio.md            domain know-how of the lead
src/portfolio/domain/                     delegation policy, row
src/portfolio/application/report.ts       the report and the table
src/edge/                                 world-check, the page, main
```

## What the agent did

| The agent read | and therefore |
|---|---|
| ADR-002: only through world-check | `src/edge/worlds.ts` imports `portfolio()` from the checker; the domain gets plain rows; a check forbids `readFileSync` in `src/portfolio` |
| ADR-001: thresholds only in the domain | `BY_LEVEL` in `delegation.ts`; a check forbids `level >= 4` anywhere else |
| rule R1: worlds, not teams | no owner column, no ranking, no "worst project" - a check forbids the words |
| skill: findings first | the first line of `delegation()` is INV-1 |

## Try it

From this folder (Node 24):

```
node src/edge/main.ts ..
```

```
level  findings  delegation                  project
L1     0         agent pairs with a person   01-business-first-parking-fees
                 next: a glossary the code follows; invariants, each protected by a test
L1     0         agent pairs with a person   02-domain-language-library-loans
                 next: invariants, each protected by a test
L2     0         agent with review           03-invariants-event-tickets
                 next: at least one architecture decision; layers or bounded contexts that the code keeps
L2     0         agent with review           04-decisions-invoicing
                 next: layers or bounded contexts that the code keeps
L3     0         agent with review           05-layers-clinic-appointments
                 next: AGENTS.md, rules and skills for the agent; gates, and everything green
L3     0         agent with review           06-bounded-contexts-webshop
                 next: AGENTS.md, rules and skills for the agent; gates, and everything green
L3     0         agent with review           07-agent-instructions-insurance-claims
                 next: gates, and everything green
L4     0         agent alone                 08-gates-payment-orders
                 next: a change request, done and traced
L5     0         agent alone                 09-change-request-subscription-billing
L5     0         agent alone                 10-portfolio-world-maturity

2 agent pairs with a person, 5 agent with review, 3 agent alone

written: out/portfolio.html
```

`out/portfolio.html` is the same as a page, with every finding and rung
listed. By default the report does not run the tests of the other projects
(that needs all five toolchains); `--tests` runs them too.

Read the table top to bottom and you have read the tutorial: every step
added one rung.

**Break it.** Add a requirement without a test to step 04 -
`## REQ-9: Invoices are sent as e-mail` at the end of its `requirements.md`:

```
L0     1         fix the world first         04-decisions-invoicing
```

One untested requirement, and a project at L2 drops to L0 and is taken
away from the agent until the world holds again.

**Give your agent a change.** *"Show for each project how its level changed
since last week."* Expect the agent to write the change request first and
to find in the impact analysis that the report keeps no history yet - where
last week's levels come from is a question for the lead.

## Changed since step 09

| | World |
|---|---|
| new | a project whose domain is the worlds themselves |
| new | delegation policy (ADR-001) as domain know-how of a lead |
| same | everything else - the parts of a world are complete |

## Where to go from here

Take one of your own projects and give it a `world/` folder. Start with
step 01: requirements with tests. Run `world-check`, read the next rung,
climb one rung at a time - only as far as agents will work there.
