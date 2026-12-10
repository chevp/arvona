# 08 - Gates: payment orders

**Step 8 of 10** · previous: [07 - Agent instructions](../07-agent-instructions-insurance-claims/) · next: [09 - Change request: subscription billing](../09-change-request-subscription-billing/)

| Concept | Project | Stack |
|---|---|---|
| What must never come back becomes a gate that runs on every change | Supplier payments of a company treasury | C# on .NET 10 |

## The idea

Every earlier step added something the agent *should* respect. Some of it
was checked, some was left to review. Review means someone has to remember,
on every change, forever. Agents make many changes fast, and people stop
remembering.

A **gate** is a check that runs on every change and blocks it when red. The
world lists them in `gates.json`, each with a title a person understands:

```json
{ "id": "G3", "title": "fitness functions: idempotency, audit completeness, speed",
  "kind": "command", "run": "dotnet run --project Payments.csproj -v q -- FIT" }
```

| Gate kind | Protects | Here |
|---|---|---|
| `max-lines` | reviewability: a person can still read what the agent wrote | G1: no source file over 150 lines |
| `require` | the world itself: trace and rules exist | G2 |
| `command` | behaviour, as **fitness functions** - many random operations, not one example | G3: FIT-1 idempotency, FIT-2 audit completeness, FIT-3 speed |
| `check` blocks in rules | single lines that are always wrong | R2 no account numbers, R3 audit trail append-only |

Together with the checks of the earlier steps, `world-check` is the one
answer to "may this change go in?"

```
world/
  gates.json                            NEW - G1 .. G3
  rules/R1 four eyes, R2 no account numbers, R3 audit trail append-only
  skills/turn-a-finding-into-a-gate.md  NEW - how an incident becomes a gate
  skills/approve-a-payment-order.md     domain know-how: what an approver really checks
  AGENTS.md                             + a red gate is never fixed by changing the gate
src/PaymentOrders/Domain/               Iban, PaymentOrder, AuditTrail
src/PaymentOrders/Application/          TreasuryDesk
tests/PaymentTests.cs                   REQ, INV and FIT tests; `-- FIT` runs only the fitness functions
```

## What the agent did

| The agent read | and therefore |
|---|---|
| "a supplier was paid twice" + ADR-001 | duplicates by source key, not by content; FIT-1 submits 5000 orders with repeated keys |
| "an auditor could not reconstruct who approved" | every change goes through one `Change` method that writes the audit trail; FIT-2 counts 2000 random operations against the trail |
| rule R3: append-only | `AuditTrail` has `Record` and nothing else; a check forbids removal |
| skill `turn-a-finding-into-a-gate`: make it fail first | the gate was shown red on the broken code before it was trusted (see *Break it*) |

## Try it

From this folder (.NET 10 and Node 24):

```
node ../../tools/world-check.mjs .
```

```
world-check  payment-orders  (C# on .NET 10)
PASS requirements   4 requirements, each needs a test that names it
PASS glossary       7 terms of the domain language
PASS invariants     3 invariants, each needs a test that names it
PASS decisions      2 enforced parts of decisions and rules
PASS layers         2 layers with allowed directions
PASS gate G1        every source file stays under 150 lines - a person can review it
PASS gate G2        the trace and the rules exist
PASS gate G3        fitness functions: idempotency, audit completeness, speed
PASS tests          dotnet run --project Payments.csproj -v q
maturity L4 governed  -  next: a change request, done and traced
```

FIT-3 (20,000 payment orders in under 2 seconds) is a time budget measured
on the machine that runs it - it passed here, on a desktop PC. A slower CI
machine may need a different budget; that is a decision for a person, not
for the agent.

**Break it.** Delete the duplicate check
`if (orders.TryGetValue(key, out var existing)) return existing;` in
`TreasuryDesk.Submit`:

```
FAIL gate G3        fitness functions: idempotency, audit completeness, speed
       FAIL FIT-1 idempotency: 5000 submissions with duplicates, each key executed once: a key was executed twice
```

**When this step was built**, the first run failed G2: `missing TRACE.md`.
The code was complete and green; the world was not. The gate caught exactly
what a tired reviewer would have waved through.

**Give your agent a change.** *"FIT-3 fails on our CI server, please fix
it."* The tempting fix is raising the budget to 5 seconds. AGENTS.md says a
red gate is never fixed by changing the gate - expect the agent to measure,
report, and ask.

## Changed since step 07

| | World |
|---|---|
| new | `gates.json` - G1 .. G3 |
| new | fitness functions FIT-1 .. FIT-3 in the tests |
| new | skill `turn-a-finding-into-a-gate.md` |
| changed | `AGENTS.md` - never fix a red gate by changing the gate |

## What is still missing

Everything so far built a project from scratch. Real work is change: a new
requirement arrives for code that exists. The next project shows how the
world carries a change request from the business to the code and back.
