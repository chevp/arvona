package clinic.application;

import clinic.domain.Appointment;

/** Port: delivers a reminder to a patient (REQ-4). */
public interface ReminderSender {
    void send(Appointment appointment);
}
