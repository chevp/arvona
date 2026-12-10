# Trace

| Source | Layer | Code | Test |
|---|---|---|---|
| REQ-1 book a free slot | domain, application | `Slot`, `Calendar.book`, `FrontDesk.book` | `REQ-1 ...` |
| REQ-2 2 hours lead time | domain | `Calendar.MIN_LEAD_TIME` | `REQ-2 ...` |
| REQ-3 late cancellation | domain | `Calendar.FREE_CANCELLATION`, `Appointment.lateCancellation` | `REQ-3 ...` |
| REQ-4 reminder 24 h before | domain, application, infrastructure | `Calendar.dueForReminder`, `FrontDesk.sendReminders`, port `ReminderSender`, `ConsoleReminderSender` | `REQ-4 ...` |
| INV-1, INV-2 | domain | `Calendar.book` | `INV-1 ...`, `INV-2 ...` |
| ADR-001 ports and adapters | all | `layers.json`; ports `Clock`, `ReminderSender` | `layers` check |
| ADR-002 time from a port | application, infrastructure | `Clock`, `SystemClock` | `decisions` check; fake clock in tests |
