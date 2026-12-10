# Invariants

## INV-1: A payment order is executed at most once

## INV-2: The approver of a payment order is never its submitter

## INV-3: Status only moves forward

Submitted -> Approved -> Executed, or Submitted -> Executed for small ones,
or to Rejected. Never back.
