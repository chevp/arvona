# ADR-002: Time comes from the Clock port

Status: accepted (2026-06-01)

## Context

REQ-2, REQ-3 and REQ-4 all depend on "now". Code that reads the system clock
cannot be tested at 23:59 on the day before an appointment.

## Decision

Domain and application code never read the system clock. The application
asks its `Clock` port; only infrastructure reads the real time.

```check
{ "id": "ADR-002", "forbid": "LocalDateTime\\.now|Instant\\.now|System\\.currentTimeMillis|LocalDate\\.now", "in": "src/clinic/domain", "because": "the domain gets the time passed in" }
```

```check
{ "id": "ADR-002", "forbid": "LocalDateTime\\.now|Instant\\.now|System\\.currentTimeMillis|LocalDate\\.now", "in": "src/clinic/application", "because": "use cases ask the Clock port" }
```
