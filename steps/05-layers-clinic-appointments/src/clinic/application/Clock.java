package clinic.application;

import java.time.LocalDateTime;

/** Port: what time it is (ADR-002). */
public interface Clock {
    LocalDateTime now();
}
