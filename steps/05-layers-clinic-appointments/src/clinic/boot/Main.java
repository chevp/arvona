package clinic.boot;

import clinic.application.FrontDesk;
import clinic.domain.Calendar;
import clinic.infrastructure.ConsoleReminderSender;
import clinic.infrastructure.SystemClock;

/** Wires the adapters into the use cases. */
public final class Main {
    public static void main(String[] args) {
        FrontDesk desk = new FrontDesk(new Calendar(), new SystemClock(), new ConsoleReminderSender());
        System.out.println("front desk ready, " + desk.sendReminders() + " reminders sent");
    }
}
