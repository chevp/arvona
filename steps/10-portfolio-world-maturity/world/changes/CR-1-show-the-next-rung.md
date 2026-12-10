# CR-1: Show the next rung for every project

Status: done
Affects: REQ-4
Requested by: the lead, 2026-11-09

## Why

The report said "L2 - agent with review". The next question was always
"and what do we need for L3?" - answered by reading the checker's code.

## Impact analysis

| World part | Impact |
|---|---|
| requirements | REQ-4 is new |
| glossary | new term **Rung** (`next`) |
| invariants | none |
| decisions | ADR-002: the rung comes from `world-check` (`maturity().next`), not computed again |
| architecture | domain: `Row.next`; edge: passes it through; page: a column |
| tests | `CR-1 REQ-4 ...` |

## Result

Done 2026-11-10.
