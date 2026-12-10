# Arvona - worlds for coding agents

A coding agent writes code fast. Whether the code is *right* depends on what
the agent knows: the business requirement, the language of the domain, the
rules that must never break, the decisions of the architecture.

Arvona shows, in ten small projects, how to give an agent that knowledge as a
**world**: a `world/` folder next to the code that the agent reads before it
writes a line. Each project is a different business with a different stack -
parking fees, library loans, event tickets, invoicing, clinic appointments, a
webshop, insurance claims, payment orders, subscription billing. The coding is
a side effect. **Business requirements, domain know-how and architecture
governance drive it.**

## Follow the steps

Each folder in `steps/` is one project and adds one concept. Read them in
order; every README says what is new and what is still missing.

| Step | Concept | Project | Stack | Level |
|---|---|---|---|---|
| [01](steps/01-business-first-parking-fees/) | Business first: requirements with acceptance criteria | Parking fees | TypeScript | L1 |
| [02](steps/02-domain-language-library-loans/) | Domain language: a glossary the code follows | Library loans | Java | L1 |
| [03](steps/03-invariants-event-tickets/) | Invariants: what must always hold | Event tickets | C# | L2 |
| [04](steps/04-decisions-invoicing/) | Decisions: ADRs with enforced parts | Invoicing | Rust | L2 |
| [05](steps/05-layers-clinic-appointments/) | Layers: allowed dependency directions | Clinic appointments | Java | L3 |
| [06](steps/06-bounded-contexts-webshop/) | Bounded contexts: one model per team | Webshop | TypeScript | L3 |
| [07](steps/07-agent-instructions-insurance-claims/) | Agent instructions: AGENTS.md, rules, skills | Insurance claims | Python | L3 |
| [08](steps/08-gates-payment-orders/) | Gates: fitness functions on every change | Payment orders | C# | L4 |
| [09](steps/09-change-request-subscription-billing/) | Change requests: the world changes first | Subscription billing | TypeScript | L5 |
| [10](steps/10-portfolio-world-maturity/) | Portfolio: maturity decides delegation | Report over all steps | TypeScript | L5 |

Every step README has the same parts: *The idea*, *What the agent did*,
*Try it* (with real output), *Break it*, *Give your agent a change*,
*Changed since the step before* and *What is still missing*.

## A world

```
world/
  project.json              name, stack, source folder, test command
  AGENTS.md                 how to work here, what to decide alone, what to ask
  business/requirements.md  REQ-n with acceptance criteria
  domain/glossary.md        Term | Meaning | In code | Avoid
  domain/invariants.md      INV-n - what must always hold
  architecture/decisions/   ADR-n, with check blocks the checker enforces
  architecture/layers.json  or contexts.json - who may use whom
  rules/                    R-n, rules for the agent, some enforced
  skills/                   domain know-how and procedures
  gates.json                checks that block a change when red
  changes/                  CR-n change requests with Status and Affects
TRACE.md                    requirement -> code -> test
CLAUDE.md                   @world/AGENTS.md - so Claude Code reads the world
```

No step needs all of it. Step 01 has only `requirements.md`; every step adds
a part.

## world-check

One checker for all stacks, with no dependencies
([tools/world-check.mjs](tools/world-check.mjs), Node 22 or newer):

```
node tools/world-check.mjs steps/03-invariants-event-tickets
node tools/world-check.mjs steps/03-invariants-event-tickets --no-tests
node tools/world-check.mjs --portfolio steps
```

It checks that every requirement and invariant is named by a test, the code
avoids the words the glossary avoids, the enforced parts of decisions and
rules hold, the code keeps its layers and contexts, every done change request
is traced, the gates are green and the tests pass. Then it names the
**maturity level** of the world and the next rung:

| Level | | The world has |
|---|---|---|
| L0 | code only | nothing an agent can read |
| L1 | required | requirements, each with a test, tests green |
| L2 | domain-backed | + glossary the code follows, invariants with tests |
| L3 | architected | + decisions, layers or contexts the code keeps |
| L4 | governed | + AGENTS.md, rules, skills, gates - all green |
| L5 | evolving | + a change request, done and traced |

## What you need

| Steps | Toolchain |
|---|---|
| all | Node 22 or newer for world-check |
| 01, 06, 09, 10 | Node 24 (runs TypeScript directly) |
| 02, 05 | Java 21 (JDK) |
| 03, 08 | .NET 10 SDK |
| 04 | Rust (cargo) |
| 07 | Python 3.10 or newer |

With `--no-tests` every world can be checked with Node alone.

## Use it with your agent

Open a step folder in Claude Code (or another agent that reads `AGENTS.md`)
and give it the change from *Give your agent a change*. Then run
`world-check`. The point is not whether the agent writes good code - it is
whether the world told it enough to write the *right* code.

## License

MIT
