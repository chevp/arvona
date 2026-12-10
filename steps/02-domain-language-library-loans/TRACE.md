# Trace

| Requirement | Domain terms | Code | Test |
|---|---|---|---|
| REQ-1 at most 5 loans | Member, Loan | `Library.MAX_LOANS_PER_MEMBER`, `Library.lend` | `REQ-1 a member has at most 5 loans at a time` |
| REQ-2 due after 28 days | Loan, Due date | `Loan.PERIOD_DAYS`, `Loan` constructor | `REQ-2 a loan is due 28 days after it starts` |
| REQ-3 renew twice, not while a hold waits | Renewal, Hold, Title | `Loan.MAX_RENEWALS`, `Library.renew` | `REQ-3 a loan can be renewed twice`, `REQ-3 no renewal while a hold waits` |
| REQ-4 returned copy goes to the oldest hold | Copy, Hold, Title | `Library.giveBack`, `keptForHold` | `REQ-4 a returned copy goes to the oldest hold` |
