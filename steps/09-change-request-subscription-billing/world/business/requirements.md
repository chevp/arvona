# Subscription billing - Notenblatt (a sheet music app)

Musicians subscribe to the sheet music library monthly or yearly. Billing
runs once a day.

## REQ-1: Two plans

- Monthly: CHF 12.00 for 30 days
- Yearly: CHF 120.00 for 365 days
- A new billing period is charged on its first day

## REQ-2: An upgrade from monthly to yearly takes effect immediately

*Changed by CR-1 (2026-10-02). Before: the upgrade took effect at the end of
the current period.*

- The yearly period starts on the day of the upgrade
- The unused days of the monthly period are credited (REQ-5)
- The subscriber pays the yearly price minus the credit, on the same day

## REQ-3: A failed charge is tried again three times, then the subscription pauses

- Dunning: 1, 3 and 7 days after the first failure
- After the third failed attempt the subscription is paused
- A paused subscription has no access and is not charged

## REQ-4: A cancellation ends the subscription at the end of the paid period

- No refund; the subscriber keeps access until the period ends
- Nothing is charged after that

## REQ-5: Proration by days, in favour of the subscriber

*Added by CR-1.*

- Credit = price of the old plan x unused days / days of the old period
- Rounded up to the Rappen (in favour of the subscriber, ADR-001)
