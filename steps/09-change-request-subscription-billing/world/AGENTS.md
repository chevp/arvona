# Working on subscription-billing

You are a coding agent on the billing of a subscription service. The code is
a side effect; the world below is what you work from.

## Before you start

1. Read `business/`, `domain/`, `architecture/`, `rules/` and `gates.json`.
2. Find the skill for your task in `skills/`.

## When a change request arrives

Follow `skills/carry-out-a-change-request.md`. In short: **the world
changes first, the code follows** (rule R1). A change request that touches
code but leaves `requirements.md` unchanged is still open - the next agent
would read the old rule and "fix" your code back.

## You decide alone

- code structure within the layers, names from the glossary, test design

## You ask first

- prices, the dunning schedule, rounding (ADR-001)
- a change request whose impact analysis finds a conflict with an invariant

## Done means

`node ../../tools/world-check.mjs .` passes, the change request has
`Status: done`, and a test names it.
