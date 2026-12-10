package clinic.domain;

import java.time.LocalDateTime;

/** 30 minutes in the calendar of one therapist, starting on the hour or the half hour (REQ-1). */
public record Slot(Therapist therapist, LocalDateTime start) {
    public Slot {
        if (start.getMinute() % 30 != 0 || start.getSecond() != 0 || start.getNano() != 0) {
            throw new RuleBroken("a slot starts on the hour or the half hour, not at " + start);
        }
    }

    public LocalDateTime end() {
        return start.plusMinutes(30);
    }
}
