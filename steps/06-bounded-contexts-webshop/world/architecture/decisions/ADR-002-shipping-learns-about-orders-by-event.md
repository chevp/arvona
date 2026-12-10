# ADR-002: Shipping learns about orders by event and translates them

Status: accepted (2026-07-01)

## Context

Shipping only needs weights and an address, not prices or customers.

## Decision

Ordering publishes `OrderPlaced` through its API. Shipping subscribes and
translates the event into its own `ShipmentRequest` in `inbound.ts` - the
only file of shipping that knows the event's shape (an anti-corruption layer).

## Consequences

- A change of `OrderPlaced` touches one file of shipping.
- Shipping code never sees a price.

```check
{ "id": "ADR-002", "forbid": "price|Price", "in": "src/shipping", "because": "shipping never sees a price" }
```
