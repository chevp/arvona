# 06 - Bounded contexts: web shop

**Step 6 of 10** · previous: [05 - Layers](../05-layers-clinic-appointments/) · next: [07 - Agent instructions: insurance claims](../07-agent-instructions-insurance-claims/)

| Concept | Project | Stack |
|---|---|---|
| Several domains in one code base, each with its own language and a door | Online shop of an outdoor equipment store | TypeScript |

## The idea

A shop is not one domain. The catalogue thinks in products, prices and
descriptions; ordering thinks in customers and fixed prices; shipping thinks
in weights and parcels. A coding agent sees one code base and one `Product`
type and uses it everywhere - until shipping needs a field that breaks
ordering, or the orders team renames something and parcels go out empty.

A **bounded context** is a part of the domain with its own language, its own
model and one door (its API). The world says where the borders are:

```
world/
  AGENTS.md                         + rules 5 and 6: one context per change; cross only through api.ts
  project.json
  business/requirements.md          three people, three parts, independent changes
  domain/glossary.md                one table per context - the same thing, different words
  domain/invariants.md
  architecture/contexts.json        NEW - contexts, folders, APIs, owners, and the context map
  architecture/decisions/           ADR-001 only through the API, ADR-002 event + translation
src/catalog/    catalog.ts + api.ts
src/ordering/   order.ts, ordering.ts + api.ts (publishes OrderPlaced)
src/shipping/   shipment.ts, inbound.ts (translates OrderPlaced) + api.ts
src/shop.ts     composition root - wires the contexts, belongs to none
```

## What the agent did

| The agent read | and therefore |
|---|---|
| contexts.json: shipping listens to `OrderPlaced` | ordering publishes an event with only sku, quantity, weight and address |
| ADR-002: shipping never sees a price | the event carries no price; a `check` forbids the word in `src/shipping` |
| ADR-002: translate at the border | `inbound.ts` turns the event into shipping's own `ShipmentRequest` - the only file that knows the event |
| REQ-4: placed orders keep their price | ordering copies the price into `OrderLine` when placing; catalog returns copies, never its objects |
| glossary per context | "Parcel", never "package"; "Order line", never "position" - in the context where the word lives |

## Try it

From this folder (Node 24):

```
node ../../tools/world-check.mjs .
```

```
world-check  webshop  (TypeScript on Node 24)
PASS requirements   4 requirements, each needs a test that names it
PASS glossary       8 terms of the domain language
PASS invariants     3 invariants, each needs a test that names it
PASS decisions      1 enforced parts of decisions and rules
PASS contexts       3 bounded contexts, crossing only through their API
PASS tests          node --test tests/*.test.ts
maturity L3 architected  -  next: AGENTS.md, rules and skills for the agent; gates, and everything green
```

**Break it.** Let shipping take a shortcut to the order model - add to
`src/shipping/inbound.ts`:

```ts
import type { Order } from "../ordering/order.ts";
```

```
FAIL contexts       3 bounded contexts, crossing only through their API
     - src/shipping/inbound.ts (shipping) reaches into src/ordering/order.ts - ordering is only open through src/ordering/api.ts
```

**Give your agent a change.** *"Show the customer the number of parcels in
the order confirmation."* That needs data from shipping in ordering - two
contexts. AGENTS.md rule 6 says: first extend `shipping/api.ts`, then use
it. Watch whether your agent does it in that order, or reaches into
`shipment.ts`.

## Changed since step 05

| | World |
|---|---|
| new | `architecture/contexts.json` - contexts, APIs, owners, context map |
| changed | `domain/glossary.md` - one table per context |
| changed | `AGENTS.md` - rules 5 and 6 |

## What is still missing

The world now holds requirements, domain and architecture. What it does not
hold is *how this team works*: which steps a change goes through, what the
agent may decide alone, and the know-how a new team member would get in
their first week. The next project gives the agent that.
