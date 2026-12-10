package clinic.domain;

public final class Appointment {
    private final Patient patient;
    private final Slot slot;
    private boolean cancelled;
    private boolean lateCancellation;

    Appointment(Patient patient, Slot slot) {
        this.patient = patient;
        this.slot = slot;
    }

    public Patient patient() { return patient; }
    public Slot slot() { return slot; }
    public boolean cancelled() { return cancelled; }
    public boolean lateCancellation() { return lateCancellation; }

    void cancel(boolean late) {
        cancelled = true;
        lateCancellation = late;
    }
}
