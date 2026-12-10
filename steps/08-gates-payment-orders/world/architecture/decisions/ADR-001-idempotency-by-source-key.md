# ADR-001: Duplicates are recognised by the source key, not by content

Status: accepted (2026-09-01)

## Context

Two genuine payments of the same amount to the same payee on the same day
exist (two invoices). Comparing content would block one of them. The double
payment of last year came from the same *source* (a file uploaded twice).

## Decision

Every payment order carries the idempotency key of its source. The desk
keeps one payment order per key; a second submission returns the first.
