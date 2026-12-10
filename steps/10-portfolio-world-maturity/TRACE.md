# Trace

| Source | Code | Test |
|---|---|---|
| REQ-1 one row per project | `report`, `worldsIn` | `REQ-1 ...` |
| REQ-2 a delegation for every project | `delegation` (ADR-001) | `REQ-2 ...` |
| REQ-3 a page and a table | `src/edge/main.ts`, `page`, `table` | `REQ-3 ...` |
| REQ-4 the next rung (added by CR-1) | `Row.next` from `maturity().next` (ADR-002) | `CR-1 REQ-4 ...` |
| INV-1 a finding is never delegated alone | first line of `delegation` | `INV-1 ...` |
| INV-2 every project exactly once | `report` | `INV-2 ...` |
| R1 worlds, not teams | no names, no ranking in the page | `decisions` check |
