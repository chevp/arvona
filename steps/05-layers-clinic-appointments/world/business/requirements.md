# Clinic appointments - Physio am Park

The practice has four therapists and takes appointments by phone today.
Patients want to book online; the front desk keeps the phone. Both must work
on the same calendar, and next year the practice wants an app as well - the
rules must not be written three times.

## REQ-1: A patient books a free slot of a therapist

- Slots are 30 minutes long and start on the hour or the half hour
- Given a slot of a therapist is free
- When a patient books it
- Then the patient has an appointment in that slot

## REQ-2: No appointment less than 2 hours ahead

- Given a slot starts in less than 2 hours
- Then it cannot be booked (the therapist needs time to prepare)

## REQ-3: Cancelling later than 24 hours before is a late cancellation

- A patient may cancel any appointment
- Cancelling 24 hours or more before the start is free
- Cancelling later is recorded as a late cancellation, which the practice charges

## REQ-4: A reminder 24 hours before

- 24 hours before an appointment, the patient gets a reminder
- A cancelled appointment gets no reminder
