package clinic.infrastructure;

import clinic.application.Clock;
import java.time.LocalDateTime;

/** Adapter: the real time - the only place that reads it. */
public final class SystemClock implements Clock {
    @Override
    public LocalDateTime now() {
        return LocalDateTime.now();
    }
}
