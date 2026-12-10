package clinic.infrastructure;

import clinic.application.ReminderSender;
import clinic.domain.Appointment;

/** Adapter: prints reminders. A real practice plugs in SMS or e-mail here. */
public final class ConsoleReminderSender implements ReminderSender {
    @Override
    public void send(Appointment appointment) {
        System.out.printf("Reminder for %s: %s with %s%n",
                appointment.patient().name(), appointment.slot().start(), appointment.slot().therapist().name());
    }
}
