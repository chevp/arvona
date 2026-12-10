# Trace

| Source | Code | Test |
|---|---|---|
| REQ-1 two plans | `plan.ts`, `Subscription.dueToday` | `REQ-1 ...` |
| REQ-2 upgrade immediately (changed by CR-1) | `Subscription.upgrade`, `BillingRun.upgrade` | `CR-1 REQ-2 ...` |
| REQ-3 dunning, then pause | `DUNNING_DAYS`, `dueToday`, `chargeFailed` | `REQ-3 ...` |
| REQ-4 cancellation at period end | `cancel`, `dueToday` | `REQ-4 ...` |
| REQ-5 proration (added by CR-1) | `proration.ts` (ADR-001: rounded up) | `CR-1 REQ-5 ...` |
| INV-1 charged at most once | `chargedPeriods`; `BillingRun.upgrade` marks the new period | `INV-1 ...`, `CR-1 REQ-2 ...` |
| INV-2 upgrade never costs more (added by CR-1) | `upgradeCharge` | `CR-1 INV-2 ...` |
| INV-3 paused or cancelled never charged | first line of `dueToday` | `INV-3 ...` |
| CR-1 upgrades with proration | see REQ-2, REQ-5, INV-2 | `tests/cr-1.test.ts` |
| CR-2 downgrades | proposed, not carried out | - |
