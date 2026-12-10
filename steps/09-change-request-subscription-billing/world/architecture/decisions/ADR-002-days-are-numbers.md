# ADR-002: A day is an integer day number (UTC)

Status: accepted (2026-06-10)

Billing compares and adds days. The domain uses day numbers (days since
1970-01-01, UTC); only the edges convert from and to dates. No time of day,
no time zones in the domain.

```check
{ "id": "ADR-002", "forbid": "new Date|Date\\.now", "in": "src/billing/domain", "because": "the domain works with day numbers" }
```
