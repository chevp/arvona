# R2: No account numbers in source code

Real IBANs never appear in `src/`. Tests use the published example IBANs of
the Swiss banks.

```check
{ "id": "R2", "forbid": "CH\\d{2}\\s?\\d{4}", "in": "src/", "because": "no account numbers in source code" }
```
