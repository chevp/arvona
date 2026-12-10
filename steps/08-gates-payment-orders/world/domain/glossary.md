# Glossary - treasury

| Term | Meaning | In code | Avoid |
|---|---|---|---|
| **Payment order** | the instruction to pay a payee an amount on a due date | `PaymentOrder` | transaction, transfer |
| **Payee** | who receives the money | `Payee` | recipient, beneficiary, vendor |
| **Submitter** | the treasury employee who enters a payment order | `Submitter` | user, creator |
| **Approver** | the second person who approves a large payment order | `Approver` | signer, reviewer |
| **Idempotency key** | the identity of a payment order's source, to recognise duplicates | `IdempotencyKey` | requestId, nonce |
| **Execution** | handing the payment order to the bank | `Execute` | process, send |
| **Audit trail** | the append-only record of every status change | `AuditTrail` | log, history |
