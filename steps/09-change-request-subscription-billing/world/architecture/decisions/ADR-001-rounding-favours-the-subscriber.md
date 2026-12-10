# ADR-001: Money in Rappen; every rounding favours the subscriber

Status: accepted (2026-06-10)

## Context

Consumer protection complaints cost more than the Rappen they are about.

## Decision

Amounts are integers in Rappen. Where a computation must round, it rounds in
favour of the subscriber: credits up, charges down. `Math.round` (which
rounds half up, in nobody's favour in particular) is not used.

```check
{ "id": "ADR-001", "forbid": "Math\\.round|toFixed", "in": "src/billing", "because": "rounding is explicit and favours the subscriber" }
```
