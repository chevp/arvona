# ADR-001: The assessment is a pure function of claim and tariff

Status: accepted (2026-08-03)

## Context

The supervisory authority can ask why a claim was paid as it was, years
later. An assessment that depends on hidden state cannot be explained.

## Decision

`assess(claim, tariff)` in the domain layer has no side effects and reads no
clock, file or network. The same claim and tariff always give the same
decision.

```check
{ "id": "ADR-001", "forbid": "import (os|random|datetime|time)\\b|from (os|random|datetime|time) import", "in": "src/claims/domain", "because": "the assessment is a pure function of claim and tariff" }
```
