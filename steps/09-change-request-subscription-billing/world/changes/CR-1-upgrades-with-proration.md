# CR-1: Upgrades take effect immediately, with proration

Status: done
Affects: REQ-2, REQ-5
Requested by: product management, 2026-10-02

## Why

Subscribers who upgrade want the yearly price now, not in three weeks. 14 %
of the upgrade clicks last quarter were abandoned on the page that said
"your yearly plan starts on ...".

## Impact analysis

| World part | Impact |
|---|---|
| requirements | REQ-2 changes (immediately instead of at period end); REQ-5 is new (proration by days) |
| glossary | new term **Proration** (`proration`, `credit`); "refund" stays avoided - a credit is not a refund |
| invariants | new INV-2: an upgrade never costs more than the new plan; INV-1 must still hold - the yearly period starts on upgrade day, so the run must not charge it a second time that day |
| decisions | ADR-001 applies: the credit is rounded **up**; ADR-002: unused days are day-number arithmetic |
| architecture | domain: new `proration.ts`; `subscription.ts` gets `upgrade`; application: `BillingRun.upgrade` |
| tests | new `tests/cr-1.test.ts`; REQ-2 test rewritten; INV-2 test new |

## Result

Done 2026-10-05. Tests: `CR-1 ...` in `tests/cr-1.test.ts`.
