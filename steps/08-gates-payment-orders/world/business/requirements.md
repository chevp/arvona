# Payment orders - treasury of Alpenmetall AG

The treasury pays about 600 suppliers a month. Last year a supplier was paid
twice (CHF 48,000) because a payment file was uploaded twice, and an auditor
could not reconstruct who had approved a CHF 120,000 payment.

## REQ-1: A payment order names a valid IBAN, an amount and a due date

- The IBAN of the payee must pass the ISO 13616 checksum (mod 97)
- The amount is positive

## REQ-2: Payment orders above CHF 50,000 need a second person

- A payment order above CHF 50,000 is executed only after an approver who is
  not the submitter approved it
- Smaller payment orders are executed without approval

## REQ-3: A payment order is executed at most once

- Every payment order carries the idempotency key of its source (file line, invoice number)
- Submitting the same key again returns the existing payment order and executes nothing

## REQ-4: Every status change is in the audit trail

- Who, when, from which status to which status
