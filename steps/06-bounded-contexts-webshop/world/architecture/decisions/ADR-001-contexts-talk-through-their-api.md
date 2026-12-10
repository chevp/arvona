# ADR-001: Bounded contexts talk only through their API

Status: accepted (2026-07-01)

## Context

Three people change three parts of the shop independently. In the old shop
the packing code read the order objects directly; when the orders team
renamed a field, parcels went out empty.

## Decision

Each context (`architecture/contexts.json`) has one `api.ts`. Other contexts
import only that file. The API exposes plain data (types and events), never
the context's own classes.

## Consequences

- A context can rename anything that is not in its `api.ts`.
- `world-check` reports every import that crosses a context border
  anywhere but the API.
