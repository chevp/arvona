# 05 - Layers: clinic appointments

**Step 5 of 10** · previous: [04 - Decisions](../04-decisions-invoicing/) · next: [06 - Bounded contexts: web shop](../06-bounded-contexts-webshop/)

| Concept | Project | Stack |
|---|---|---|
| Architecture as allowed directions between layers | Appointment booking of a physiotherapy practice | Java 21 |

## The idea

An ADR is a sentence: "dependencies point inward". An agent reads it, agrees,
and three sessions later adds `import clinic.infrastructure.SystemClock` to
the domain because it was the shortest way to get the time. Nobody notices
until the website team copies the booking rules because they could not use
them without the database.

Architecture that an agent can keep must be **data**: which layers exist,
which folder each one is, and which other layers each may use.

```
world/
  AGENTS.md                         + rule 5: every file in one layer, only allowed directions
  project.json
  business/requirements.md          front desk, website and next year an app - one set of rules
  domain/glossary.md, invariants.md
  architecture/layers.json          NEW - domain, application, infrastructure, boot + may_use
  architecture/decisions/           ADR-001 ports and adapters, ADR-002 time from a port
src/clinic/domain/                  Patient, Therapist, Slot, Appointment, Calendar
src/clinic/application/             FrontDesk (use cases) + ports Clock, ReminderSender
src/clinic/infrastructure/          SystemClock, ConsoleReminderSender (adapters)
src/clinic/boot/                    Main - wires adapters into use cases
tests/ClinicTest.java               fake clock, fake sender - no database, no waiting
```

`world-check` reads the `import` lines of every file, finds the layer of
each target, and compares it with `may_use`. The same check works for
TypeScript `import`, C# `using`, Rust `use crate::` and Python `import`.

## What the agent did

| The agent read | and therefore |
|---|---|
| REQ-4 needs to send a message | declared a port `ReminderSender` in application; the console adapter lives in infrastructure |
| ADR-002 and REQ-2/3/4 all need "now" | `Clock` port; the domain gets `now` as a parameter; only `SystemClock` reads the real time |
| "the rules must not be written three times" | all rules in `Calendar` (domain); `FrontDesk` only orchestrates |
| AGENTS.md rule 5: "move the code, not the rule" | when the reminder logic wanted the clock, it moved the time window into `Calendar.dueForReminder(now)` instead of importing the clock |

The tests run Monday 09:00 appointments at "Sunday 09:01" without waiting a
day - a direct consequence of the architecture, not extra test effort.

## Try it

From this folder (JDK 21 and Node 24):

```
node ../../tools/world-check.mjs .
```

```
world-check  clinic-appointments  (Java 21)
PASS requirements   4 requirements, each needs a test that names it
PASS glossary       6 terms of the domain language
PASS invariants     2 invariants, each needs a test that names it
PASS decisions      2 enforced parts of decisions and rules
PASS layers         4 layers with allowed directions
PASS tests          javac -d out @sources.txt && java -cp out ClinicTest
maturity L3 architected  -  next: AGENTS.md, rules and skills for the agent; gates, and everything green
```

**Break it.** Add `import clinic.infrastructure.SystemClock;` to
`src/clinic/domain/Calendar.java`:

```
FAIL layers         4 layers with allowed directions
     - src/clinic/domain/Calendar.java (domain) uses src/clinic/infrastructure/SystemClock (infrastructure) - domain may use: nothing
```

The code still compiles and every test still passes. Only the world knows
that this import is wrong.

**Give your agent a change.** *"Send the reminder by SMS through the
provider's HTTP API."* Where does the HTTP code go, and what changes in
`FrontDesk`? The answer the world expects: a new adapter in infrastructure,
one changed line in `boot/Main.java`, and nothing else.

## Changed since step 04

| | World |
|---|---|
| new | `architecture/layers.json` - layers, folders, allowed directions |
| new | ADR-001 and ADR-002 for this project; ADR-002's checks apply per folder |
| changed | `AGENTS.md` - rule 5 |

## What is still missing

Layers separate *technical* concerns inside one domain. The next project has
several domains in one code base - and the hardest boundaries are between
those.
