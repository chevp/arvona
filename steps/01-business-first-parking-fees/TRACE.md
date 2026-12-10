# Trace

Why each piece of code exists. An agent keeps this table up to date in the
same change as the code.

| Requirement | Code | Test |
|---|---|---|
| REQ-1 first 30 minutes free | `FREE_MINUTES`, early return in `feeInRappen` | `REQ-1 the first 30 minutes are free` |
| REQ-2 CHF 2.50 per started hour | `HOURLY_RAPPEN`, `Math.ceil(rest / 60)` | `REQ-2 every started hour costs CHF 2.50` |
| REQ-3 at most CHF 18.00 per day | `DAILY_CAP_RAPPEN`, `fullDays`, `Math.min` | `REQ-3 a day costs at most CHF 18.00` |
| REQ-4 lost ticket CHF 30.00 | `Ticket` kind `lost`, `LOST_TICKET_RAPPEN` | `REQ-4 a lost ticket costs CHF 30.00` |
