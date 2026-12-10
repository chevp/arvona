# Working on portfolio

You are a coding agent on the portfolio report of an engineering lead. The
lead owns many projects and must answer one question every week: **which
projects may an agent change on its own, and what is missing in the others?**

The code is a side effect; the world below is what you work from.

## Before you start

1. Read `business/`, `domain/`, `architecture/`, `rules/` and `gates.json`.
2. The delegation policy is domain know-how of the lead: `skills/read-the-portfolio.md`.

## You decide alone

- how the report looks, code structure within the layers, test design

## You ask first

- anything that changes the delegation policy (ADR-001) - it decides how
  much an agent may do alone in every other project
- reading a world in any way other than through `world-check` (ADR-002)

## Done means

`node ../../tools/world-check.mjs .` passes and `TRACE.md` is current.
