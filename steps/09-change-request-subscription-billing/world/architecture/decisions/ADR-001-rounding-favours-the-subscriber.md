# ADR-001: Money in Rappen; every rounding favours the subscriber

Status: accepted (2026-06-10)

## Context

Consumer protection complaints cost more than the Rappen they are about.

## Decision

Amounts are integers in Rappen. Where a computation must round, it rounds in
favour of the subscriber: credits up with `Math.ceil`, charges down with
`Math.floor`.

```check
{ "id": "ADR-001", "forbid": "Math\\.round|toFixed", "in": "src/billing", "because": "rounding is explicit and favours the subscriber" }
```
