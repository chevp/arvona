# ADR-003: Invoice numbers come from one sequence, owned by the ledger

Status: accepted (2026-05-03)

## Context

The spreadsheet derived numbers from the date and a counter typed by hand.
Two invoices got the same number.

## Decision

Only `Ledger::issue` assigns numbers, from a counter per year that the
ledger owns. No code derives a number from the clock or from randomness.

## Consequences

- An invoice is a draft (no number) until the ledger issues it.
- The year is passed in by the caller; the library does not read the clock.

```check
{ "id": "ADR-003", "forbid": "SystemTime|Instant::now|rand::", "in": "src/", "because": "numbers come from the ledger's sequence, not from the clock or randomness" }
```
