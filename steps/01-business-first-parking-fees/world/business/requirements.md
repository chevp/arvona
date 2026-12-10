# Parking fees - City Garage Nord

The garage replaces its pay machines. The new machine computes the fee from
the entry and exit time on the ticket. Prices are set by the city council
(decision 2026-03) and must be reproduced exactly - a cent too much is a
complaint, a cent too little is lost revenue.

All amounts are in Swiss francs (CHF).

## REQ-1: The first 30 minutes are free

- Given a car stays 30 minutes or less
- When the driver pays
- Then the fee is CHF 0.00

## REQ-2: Every started hour costs CHF 2.50

- Given a car stays longer than 30 minutes
- When the driver pays
- Then every started hour costs CHF 2.50, counted from entry
  (31 minutes = 1 hour = CHF 2.50; 61 minutes = 2 hours = CHF 5.00)

## REQ-3: A day costs at most CHF 18.00

- Given a car stays several hours within one 24-hour period
- When the hourly fees would exceed CHF 18.00
- Then the fee for that 24-hour period is CHF 18.00
- And each further started 24-hour period is charged again under REQ-2 and REQ-3

## REQ-4: A lost ticket costs CHF 30.00

- Given the driver has lost the ticket
- When the driver pays
- Then the fee is CHF 30.00, regardless of how long the car stayed
