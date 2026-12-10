# ADR-002: Domain code returns errors, it does not panic

Status: accepted (2026-05-02)

## Context

The invoicing library runs inside the workshop's desktop app. A panic takes
the whole app down, with an unsaved invoice on the screen.

## Decision

Code under `src/` returns `Result` for every failure the business can
cause. `unwrap()`, `expect()` and `panic!` are not used there. Tests may
use them.

## Consequences

- Every error is a variant of `InvoiceError` and can be shown to the user.

```check
{ "id": "ADR-002", "forbid": "\\.unwrap\\(\\)|\\.expect\\(|panic!", "in": "src/", "because": "domain code returns Result instead of panicking" }
```
