package clinic.domain;

import java.time.Duration;
import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.List;

/** All appointments of the practice; the only place that creates or cancels one. */
public final class Calendar {
    static final Duration MIN_LEAD_TIME = Duration.ofHours(2); // REQ-2
    static final Duration FREE_CANCELLATION = Duration.ofHours(24); // REQ-3

    private final List<Appointment> appointments = new ArrayList<>();

    public Appointment book(Patient patient, Slot slot, LocalDateTime now) {
        if (Duration.between(now, slot.start()).compareTo(MIN_LEAD_TIME) < 0) {
            throw new RuleBroken("slots less than 2 hours ahead cannot be booked"); // REQ-2
        }
        if (active().stream().anyMatch(a -> a.slot().equals(slot))) {
            throw new RuleBroken("the slot is taken"); // INV-1
        }
        if (active().stream().anyMatch(a -> a.patient().equals(patient) && a.slot().start().equals(slot.start()))) {
            throw new RuleBroken(patient.name() + " already has an appointment at that time"); // INV-2
        }
        Appointment appointment = new Appointment(patient, slot); // REQ-1
        appointments.add(appointment);
        return appointment;
    }

    public void cancel(Appointment appointment, LocalDateTime now) {
        boolean late = Duration.between(now, appointment.slot().start()).compareTo(FREE_CANCELLATION) < 0;
        appointment.cancel(late); // REQ-3
    }

    /** Active appointments that start within the next 24 hours (REQ-4). */
    public List<Appointment> dueForReminder(LocalDateTime now) {
        return active().stream()
                .filter(a -> !a.slot().start().isBefore(now) && a.slot().start().isBefore(now.plus(FREE_CANCELLATION)))
                .toList();
    }

    public List<Appointment> active() {
        return appointments.stream().filter(a -> !a.cancelled()).toList();
    }
}
