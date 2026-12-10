# Skill: how treasury approves a payment order

What an experienced approver checks before approving, so that code and
screens support exactly these steps:

1. Is the payee known, and is the IBAN the one on file for this payee? A
   changed IBAN on a known payee is the most common fraud pattern
   ("CEO fraud") - it needs a phone call to the payee, not just a click.
2. Does the amount match the invoice?
3. Is the due date plausible (not years ahead, not in the past)?
4. Approve in the system only after 1-3; the approval is personal and is
   recorded in the audit trail with the approver's name.
