# R1: No personal data in logs or console output

The domain and application code never print or log. Claims contain names,
addresses and what people own; a log line is a data leak.

```check
{ "id": "R1", "forbid": "print\\(|logging\\.", "in": "src/", "because": "claims contain personal data; the code does not log or print" }
```
