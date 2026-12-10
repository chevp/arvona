# 03 - Invariants: event tickets

**Step 3 of 10** · previous: [02 - Domain language](../02-domain-language-library-loans/) · next: [04 - Decisions: invoicing](../04-decisions-invoicing/)

| Concept | Project | Stack |
|---|---|---|
| Some rules hold after every action, in every order | Ticket sales of a concert hall | C# on .NET 10 |

## The idea

Requirements describe situations: *given* this, *when* that, *then* the
other. A coding agent implements each situation and tests it with one
example. What no example test catches is the sequence nobody thought of:
buy, refund, buy again, refund late, buy the same seat from a second
attendee. That is how the agency sold seat C-12 twice.

An **invariant** is a rule that holds after *every* operation in *every*
order. It belongs to the domain, not to one feature, so it lives next to the
glossary:

```
world/
  AGENTS.md                    + rules 3 and 4: never break an invariant; test with random sequences
  project.json
  business/requirements.md
  domain/glossary.md
  domain/invariants.md         NEW - INV-1 .. INV-4
src/Model.cs, src/Event.cs     the domain - Event.CheckInvariants() ends every state change
tests/EventTests.cs            requirement tests + 5000 random purchases and refunds
Tickets.csproj                 one console program, no test framework needed
```

## What the agent did

| The agent read | and therefore |
|---|---|
| INV-1 "a seat is sold at most once" | checks free seats in `Buy` **and** re-checks all invariants in `CheckInvariants()` after every change |
| INV-3 "the price never changes" | `Ticket.PriceRappen` has no setter; `Refund` returns exactly that value |
| AGENTS.md rule 4: random sequences | one test runs 5000 random buys and refunds and checks the invariants after each one |
| "a refused action is fine; a broken invariant is not" | `Refused` for business refusals, `InvalidOperationException` only for a broken invariant - two different things |

## Try it

From this folder (.NET 10 and Node 24; the first build takes a few seconds):

```
node ../../tools/world-check.mjs .
```

```
world-check  event-tickets  (C# on .NET 10)
PASS requirements   4 requirements, each needs a test that names it
PASS glossary       6 terms of the domain language
PASS invariants     4 invariants, each needs a test that names it
PASS tests          dotnet run --project Tickets.csproj -v q
maturity L2 domain-backed  -  next: at least one architecture decision; layers or bounded contexts that the code keeps
```

**Break it.** Delete the line with `is already sold` in `Event.Buy`. Every
requirement test still passes - no requirement example tries to buy a sold
seat a second time from someone else. The invariant tests do not pass:

```
FAIL INV-1 INV-2 INV-4 hold after 5000 random purchases and refunds: INV-1 broken: a seat is sold twice
```

**Give your agent a change.** *"Let attendees exchange a ticket for another
seat."* Ask it how it keeps INV-1 and INV-3 during the exchange - is there a
moment where the attendee holds two seats, or none? A good agent designs the
exchange so that no such moment exists, instead of adding a test afterwards.

## Changed since step 02

| | World |
|---|---|
| new | `domain/invariants.md` - rules that hold always |
| changed | `AGENTS.md` - invariants are never broken; tested with random sequences |

## What is still missing

So far every decision fits in a requirement or a domain rule. The next
project has decisions about *how* to build - decisions an agent would
otherwise make again, differently, every session.
