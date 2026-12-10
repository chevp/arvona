# Invariants - what is always true

An invariant is not a requirement for one situation. It holds after *every*
operation, in *every* order, for *every* event. A requirement can be
changed by the business next month; an invariant changing means the business
itself changed.

## INV-1: A seat is sold at most once per event

No two valid tickets of the same event name the same seat. (The agency broke
this one.)

## INV-2: Sold seats plus free seats is the capacity

For every event: valid tickets + free seats = number of seats in the hall.
No seat disappears, no seat appears.

## INV-3: The price of a sold ticket never changes

A ticket keeps the price it was sold at, even if the category prices change
later. A refund pays back exactly that price.

## INV-4: Money in is money of valid tickets

The revenue of an event is the sum of the prices of its valid tickets.
Refunded tickets count zero, not a negative amount somewhere else.
