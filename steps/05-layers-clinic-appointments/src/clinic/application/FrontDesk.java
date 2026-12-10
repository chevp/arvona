package clinic.application;

import clinic.domain.Appointment;
import clinic.domain.Calendar;
import clinic.domain.Patient;
import clinic.domain.Slot;
import java.util.HashSet;
import java.util.Set;

/** The use cases of the practice, the same for phone, website and app. */
public final class FrontDesk {
    private final Calendar calendar;
    private final Clock clock;
    private final ReminderSender reminders;
    private final Set<Appointment> reminded = new HashSet<>();

    public FrontDesk(Calendar calendar, Clock clock, ReminderSender reminders) {
        this.calendar = calendar;
        this.clock = clock;
        this.reminders = reminders;
    }

    public Appointment book(Patient patient, Slot slot) {
        return calendar.book(patient, slot, clock.now());
    }

    public void cancel(Appointment appointment) {
        calendar.cancel(appointment, clock.now());
    }

    /** Sends each due reminder once; run it every few minutes. */
    public int sendReminders() {
        int sent = 0;
        for (Appointment appointment : calendar.dueForReminder(clock.now())) {
            if (reminded.add(appointment)) {
                reminders.send(appointment);
                sent++;
            }
        }
        return sent;
    }
}
