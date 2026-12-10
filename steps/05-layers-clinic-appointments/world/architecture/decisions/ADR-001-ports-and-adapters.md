# ADR-001: Ports and adapters, dependencies point inward

Status: accepted (2026-06-01)

## Context

The same rules must serve the front desk, the website and, next year, an
app. If the rules know about a database or a web framework, each new
channel copies them.

## Decision

Four layers (`architecture/layers.json`): domain, application,
infrastructure, boot. Dependencies point inward only. The application layer
declares ports (interfaces) for everything outside - storage, time,
messages - and infrastructure implements them.

## Consequences

- The domain and the use cases are tested without a database or a clock.
- A new channel (an app) is a new adapter, not a copy of the rules.
