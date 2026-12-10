# Working on payment-orders

You are a coding agent on the payment orders of a company treasury. A bug
here pays a supplier twice or pays the wrong account. The code is a side
effect; the world below is what you work from.

## Before you start

1. Read `business/`, `domain/`, `architecture/` and `rules/`.
2. Read `gates.json`. Every gate must be green before a change is done -
   **a red gate is never "fixed" by changing the gate.** If a gate is wrong,
   say so and let a person change it.
3. Use the skill in `skills/` that matches your task.

## How a change goes

1. Restate the change in the words of the glossary.
2. Find or write the requirement; show a new one to a person first.
3. Domain first, then application. Tests name the REQ, INV or FIT they prove.
4. Update `TRACE.md`.
5. `node ../../tools/world-check.mjs .` - every check and every gate green.

## You decide alone

- code structure within the layers, names from the glossary, test design

## You ask first

- the approval threshold (rule R1), anything about the audit trail (rule R3)
- adding, removing or relaxing a gate
