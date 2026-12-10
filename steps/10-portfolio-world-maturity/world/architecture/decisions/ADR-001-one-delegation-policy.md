# ADR-001: One delegation policy, in one place

Status: accepted (2026-11-02)

## Context

"May the agent do this alone?" was answered per project, by whoever was
asked. Two projects at the same level got different answers.

## Decision

| Level | Findings | Delegation |
|---|---|---|
| any | 1 or more | **fix the world first** (INV-1) |
| L4, L5 | none | **agent alone** - the gates decide |
| L2, L3 | none | **agent with review** - a person reviews every change |
| L1 | none | **agent pairs with a person** |
| L0 | none | **no agent** - write the requirements first |

The thresholds live in `src/portfolio/domain/delegation.ts` and nowhere else.

```check
{ "id": "ADR-001", "forbid": "level\\s*[<>]=?\\s*\\d", "in": "src/portfolio/application", "because": "thresholds of the delegation policy live only in the domain" }
```

```check
{ "id": "ADR-001", "forbid": "level\\s*[<>]=?\\s*\\d", "in": "src/edge", "because": "thresholds of the delegation policy live only in the domain" }
```
