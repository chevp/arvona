# Glossary - the language of the practice

| Term | Meaning | In code | Avoid |
|---|---|---|---|
| **Patient** | a person treated at the practice | `Patient` | client, customer, user |
| **Therapist** | a physiotherapist of the practice | `Therapist` | doctor, provider, employee |
| **Slot** | 30 minutes in the calendar of one therapist | `Slot` | timeslot, window |
| **Appointment** | a patient in a slot | `Appointment` | booking, reservation, meeting |
| **Cancellation** | a patient giving up an appointment; late if less than 24 h before | `cancel`, `lateCancellation` | storno, deletion |
| **Reminder** | the message a patient gets 24 h before | `Reminder` | alert, notification |
