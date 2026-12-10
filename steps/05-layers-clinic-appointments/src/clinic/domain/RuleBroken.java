package clinic.domain;

/** A business rule refused an action. */
public final class RuleBroken extends RuntimeException {
    public RuleBroken(String reason) {
        super(reason);
    }
}
