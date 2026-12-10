# ADR-001: Money is an integer number of Rappen

Status: accepted (2026-05-02)

## Context

Floating-point numbers cannot represent 0.10 exactly. The spreadsheet
computed VAT on floats, and one invoice was off by one Rappen.

## Decision

Every amount of money is a `Money` value that wraps an `i64` number of
Rappen. No `f32` or `f64` appears in the source code, also not for
percentages: 8.1 % is written as 81 per mille.

## Consequences

- Rounding happens in exactly one place (`Money::percent_rounded_to_5`).
- Display formatting divides by 100 only when printing.

```check
{ "id": "ADR-001", "forbid": "\\b(f32|f64)\\b", "in": "src/", "because": "money is integer Rappen, never floating point" }
```
