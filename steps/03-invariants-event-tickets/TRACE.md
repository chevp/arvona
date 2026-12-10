# Trace

| Source | Code | Test |
|---|---|---|
| REQ-1 buy a free seat | `Event.Buy` | `REQ-1 an attendee buys a ticket for a free seat` |
| REQ-2 at most 4 per attendee | `Event.MaxTicketsPerAttendee` | `REQ-2 at most 4 tickets per attendee and event` |
| REQ-3 refunds until 48 h before | `Event.RefundUntilBeforeStart`, `Event.Refund` | `REQ-3 refunds until 48 hours before the event` |
| REQ-4 price categories | `Event.PriceOf`, `Category` | `REQ-4 two price categories` |
| INV-1 a seat sold at most once | `FreeSeats` check in `Buy`, `CheckInvariants` | `INV-1 the same seat cannot be sold twice`, random operations |
| INV-2 sold + free = capacity | `CheckInvariants` | random operations |
| INV-3 price never changes | `Ticket.PriceRappen` has no setter; `Refund` returns it | `INV-3 a refund pays back the price the ticket was sold at` |
| INV-4 revenue = valid tickets | `RevenueRappen`, `CheckInvariants` | random operations |
