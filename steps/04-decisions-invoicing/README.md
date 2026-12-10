# 04 - Decisions: invoicing

**Step 4 of 10** · previous: [03 - Invariants](../03-invariants-event-tickets/) · next: [05 - Layers: clinic appointments](../05-layers-clinic-appointments/)

| Concept | Project | Stack |
|---|---|---|
| Decisions are written down once and enforced, not re-made every session | Invoices of a carpentry workshop | Rust |

## The idea

Some choices are not business rules, and not in the domain either: how to
represent money, what to do with errors, where numbers come from. A human
team makes such a choice once and remembers it. A coding agent starts every
session without that memory and makes the choice again - often differently.
On Monday money is `i64`, on Thursday a new function takes an `f64`
"just for the percentage".

An **Architecture Decision Record** (ADR) writes the choice down with its
reason. The part of it that can be checked goes into a `check` block, which
`world-check` enforces:

````
```check
{ "id": "ADR-001", "forbid": "\b(f32|f64)\b", "in": "src/", "because": "money is integer Rappen, never floating point" }
```
````

```
world/
  AGENTS.md                         + rules 4 and 5: follow ADRs; record new decisions as ADRs
  project.json
  business/requirements.md
  domain/glossary.md, invariants.md
  architecture/decisions/           NEW
    ADR-001-money-is-integer-rappen.md
    ADR-002-domain-code-does-not-panic.md
    ADR-003-numbers-come-from-one-sequence.md
src/money.rs, src/ledger.rs         the code
tests/invoicing.rs                  one test per requirement and invariant
```

## What the agent did

| The agent read | and therefore |
|---|---|
| ADR-001: no floats, also not for percentages | 8.1 % is `VAT_PER_MILLE = 81`; rounding happens only in `Money::percent_rounded_to_5` |
| ADR-002: return `Result`, never panic | every refusal is an `InvoiceError` variant; `unwrap()` only in tests |
| ADR-003: no clock, no randomness | the year is a parameter of `issue`; the library never asks what day it is |
| INV-3 + glossary "Issue": final from then on | `Draft` is mutable, `Invoice` has private fields and no setters - the type system keeps INV-3 |

The workshop's real complaint - a VAT off by one Rappen - is now impossible
by construction, and a check fails before anyone can reintroduce it.

## Try it

From this folder (Rust and Node 24):

```
node ../../tools/world-check.mjs .
```

```
world-check  invoicing  (Rust)
PASS requirements   4 requirements, each needs a test that names it
PASS glossary       6 terms of the domain language
PASS invariants     3 invariants, each needs a test that names it
PASS decisions      3 enforced parts of decisions and rules
PASS tests          cargo test --release -q
maturity L2 domain-backed  -  next: layers or bounded contexts that the code keeps
```

**Break it.** In `src/money.rs`, compute the percentage the "obvious" way:

```rust
let tenth_rappen = (self.0 as f64 * per_mille as f64) as i64;
```

The tests still pass for these amounts. The decision does not:

```
FAIL decisions      3 enforced parts of decisions and rules
     - src/money.rs:29 breaks ADR-001: money is integer Rappen, never floating point
```

**A lesson from building this step.** The glossary first listed "entry" as
a word to avoid (for line item). `world-check` then flagged
`HashMap::entry` - a Rust API, not a domain word. The fix was to the world
(the glossary), not to the code. Worlds are maintained, too.

**Give your agent a change.** *"Customers abroad pay no Swiss VAT."* That is
a business rule (a new REQ) and probably a new ADR (where is the customer's
country decided, and by whom?). Watch whether your agent proposes the ADR
before it writes code.

## Changed since step 03

| | World |
|---|---|
| new | `architecture/decisions/` - three ADRs, each with a `check` block |
| changed | `AGENTS.md` - rules 4 and 5: follow ADRs, write new ones |

## What is still missing

ADRs check single lines of code. They cannot say "the domain must not
depend on the database" - that is a rule about the *structure* of the code.
The next project adds layers.
