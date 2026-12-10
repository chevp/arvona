# R3: Tariff figures are business decisions

The deductible, the automatic limit, the covered perils and the depreciation
table are decided by the product management. They live in
exactly one place, `src/claims/domain/tariff.py`, with the date of the
decision. A coding agent asks before it changes one, also to make a test
pass or to "fix" a value that looks wrong.
