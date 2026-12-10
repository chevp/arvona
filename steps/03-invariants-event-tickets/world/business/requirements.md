# Event tickets - Konzerthaus am See

The concert hall sells its own tickets again instead of through an agency.
The agency's system once sold seat C-12 twice for the New Year's concert;
that must never happen again.

## REQ-1: An attendee buys a ticket for a free seat

- Given a seat of an event is free
- When an attendee buys it
- Then the attendee holds a ticket for that seat at the price of its category

## REQ-2: At most 4 tickets per attendee and event

- Given an attendee already holds 4 tickets for an event
- When the attendee wants another one for the same event
- Then the purchase is refused

## REQ-3: Refunds until 48 hours before the event

- Given an attendee holds a ticket
- When the attendee asks for a refund at least 48 hours before the event starts
- Then the ticket is refunded and the seat is free again
- And later than that, the refund is refused

## REQ-4: Two price categories

- Category A costs CHF 89.00, category B costs CHF 59.00
- The category belongs to the seat
