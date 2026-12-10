# R3: Tariff figures are business decisions

The deductible, the automatic limit, the covered perils and the depreciation
table are decided by the product management, not by code. They live in
exactly one place, `src/claims/domain/tariff.py`, with the date of the
decision. A coding agent never changes them on its own - not to make a test
pass, not to "fix" a value that looks wrong. It asks.
