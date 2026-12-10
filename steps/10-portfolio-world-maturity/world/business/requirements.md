# Portfolio report

An engineering lead owns the projects in `steps/`. Once a week the lead
decides how much a coding agent may do alone in each of them.

## REQ-1: One row per project

- Every folder with a `world/` is a project
- A row shows the folder, the stack, the maturity level and the number of findings

## REQ-2: A delegation for every project

- The delegation follows from level and findings, by the policy of ADR-001
- The report says it in words a person acts on, not only as a level

## REQ-3: The report is a page and a table

- `node src/edge/main.ts <dir>` prints a table and writes `out/portfolio.html`
- The page needs no server and no internet

## REQ-4: The next rung for every project below the top

*Added by CR-1.*

- For each project the report names what is missing for the next level
