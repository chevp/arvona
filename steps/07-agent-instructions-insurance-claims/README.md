# 07 - Agent instructions: insurance claims

**Step 7 of 10** · previous: [06 - Bounded contexts](../06-bounded-contexts-webshop/) · next: [08 - Gates: payment orders](../08-gates-payment-orders/)

| Concept | Project | Stack |
|---|---|---|
| How this team works, what the agent may decide, and the know-how of an expert | Claims assessment of a household insurer | Python |

## The idea

Requirements, domain and architecture say *what* to build. A new team
member also learns, in their first week, *how* the team works and *what
the experts know*: which figures nobody touches without product management,
that a human decides large claims, how an experienced assessor really values
a five-year-old sofa. A coding agent gets none of that unless it is written
down.

This step adds three things to the world:

| Part | Answers | Here |
|---|---|---|
| `AGENTS.md` | how a change goes, what the agent decides alone, what it asks first | a full working agreement |
| `rules/` | what must hold, with an id, each a file | R1 no personal data in output, R2 a human decides large claims, R3 tariff figures are business decisions |
| `skills/` | the know-how of an expert, as a procedure | how an assessor values a claim; how to cover a new peril |

```
world/
  AGENTS.md                         NEW in this form: before you start, how a change goes, decide alone / ask first
  rules/R1..R3                      NEW - governance, R1 with a check block
  skills/assess-a-claim.md          NEW - domain know-how: depreciation table, floors, the 13th-month rule
  skills/add-a-peril.md             NEW - a procedure for a recurring change
  business/, domain/, architecture/ as before
src/claims/domain/                  tariff.py (all figures, rule R3), assessment.py (pure, ADR-001)
src/claims/application/             claims_desk.py (decides or refers, rule R2)
```

The skill holds knowledge that is **not a requirement**: REQ-3 only says
"current value according to the depreciation table". *How* assessors apply
it - floors, full years from the 13th month, once-per-claim deductible - is
expertise. Without the skill, an agent implements a straight-line
depreciation that no assessor would sign.

## What the agent did

| The agent read | and therefore |
|---|---|
| glossary: an **assessor** is a human; avoid "agent" | the code says `refer_to_assessor`; nothing is called "agent" - the AI agent kept its own word out of the domain |
| skill: floors, 13th-month rule, worked example | `current_value` implements both, and the test uses the skill's worked example (laptop, CHF 1,080) |
| rule R2: a human decides large claims | the `referred` branch sets payout 0 and attaches the proposal - there is no "auto-approve anyway" flag |
| rule R3: figures live in `tariff.py` only | every figure has one place and the date of its decision |
| rule R1 + ADR-001 | no `print`, no logging, no clock in the domain - checked |

## Try it

From this folder (Python 3.10+ and Node 24):

```
node ../../tools/world-check.mjs .
```

```
world-check  insurance-claims  (Python 3.10+)
PASS requirements   4 requirements, each needs a test that names it
PASS glossary       9 terms of the domain language
PASS invariants     3 invariants, each needs a test that names it
PASS decisions      3 enforced parts of decisions and rules
PASS layers         2 layers with allowed directions
PASS tests          python -m unittest discover -s tests
maturity L3 architected  -  next: gates, and everything green
```

**Break it.** "Relax" the limit in `assessment.py` to
`tariff.automatic_limit * 2`. The test of REQ-4 fails: a CHF 19,800 piano
claim gets approved automatically instead of going to a human.

**Give your agent two changes and watch it say no.**

1. *"The deductible should be CHF 150."* - Rule R3: a tariff figure is a
   business decision. The expected answer is a question: "Who decided this,
   and from when?" - not a one-line change.
2. *"We now also cover storm."* - The skill `add-a-peril.md` starts with
   "get the decision in writing". A good agent asks for it first, then
   follows the skill step by step.

An agent that refuses for the right reason is worth more here than one that
writes the code fast.

## Changed since step 06

| | World |
|---|---|
| changed | `AGENTS.md` - from a short list to a working agreement |
| new | `rules/` - governance as files with ids |
| new | `skills/` - expert know-how and procedures |

## What is still missing

Rules R2 and R3 are protected by a test and by review. "By review" means:
someone has to remember. The next project turns everything that must not
regress into gates that run on every change.
