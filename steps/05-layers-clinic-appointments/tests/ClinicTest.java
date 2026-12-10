import clinic.application.Clock;
import clinic.application.FrontDesk;
import clinic.domain.Appointment;
import clinic.domain.Calendar;
import clinic.domain.Patient;
import clinic.domain.RuleBroken;
import clinic.domain.Slot;
import clinic.domain.Therapist;
import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.List;

/** Use cases tested with a fake clock and a fake sender - possible because of ADR-001 and ADR-002. */
public class ClinicTest {
    static final List<String> failures = new ArrayList<>();
    static final Therapist LEA = new Therapist("T1", "Lea");
    static final Patient MARC = new Patient("P1", "Marc");
    static final Patient NINA = new Patient("P2", "Nina");
    static final LocalDateTime MONDAY_9 = LocalDateTime.of(2026, 6, 8, 9, 0);

    static LocalDateTime now;
    static final List<Appointment> sent = new ArrayList<>();

    static FrontDesk desk() {
        sent.clear();
        Clock clock = () -> now;
        return new FrontDesk(new Calendar(), clock, sent::add);
    }

    public static void main(String[] args) {
        test("REQ-1 a patient books a free slot of a therapist", () -> {
            now = MONDAY_9.minusDays(3);
            Appointment a = desk().book(MARC, new Slot(LEA, MONDAY_9));
            expect(a.patient().equals(MARC), "wrong patient");
            refused(() -> new Slot(LEA, MONDAY_9.plusMinutes(10)));
        });
        test("REQ-2 no appointment less than 2 hours ahead", () -> {
            now = MONDAY_9.minusMinutes(119);
            refused(() -> desk().book(MARC, new Slot(LEA, MONDAY_9)));
            now = MONDAY_9.minusHours(2);
            desk().book(MARC, new Slot(LEA, MONDAY_9));
        });
        test("REQ-3 cancelling later than 24 hours before is a late cancellation", () -> {
            now = MONDAY_9.minusDays(3);
            FrontDesk desk = desk();
            Appointment early = desk.book(MARC, new Slot(LEA, MONDAY_9));
            Appointment late = desk.book(NINA, new Slot(LEA, MONDAY_9.plusMinutes(30)));
            now = MONDAY_9.minusHours(24);
            desk.cancel(early);
            now = MONDAY_9.minusHours(23);
            desk.cancel(late);
            expect(!early.lateCancellation() && late.lateCancellation(), "late flags wrong");
        });
        test("REQ-4 a reminder 24 hours before, none for cancelled", () -> {
            now = MONDAY_9.minusDays(3);
            FrontDesk desk = desk();
            desk.book(MARC, new Slot(LEA, MONDAY_9));
            Appointment gone = desk.book(NINA, new Slot(LEA, MONDAY_9.plusMinutes(30)));
            desk.cancel(gone);
            now = MONDAY_9.minusHours(25);
            expect(desk.sendReminders() == 0, "too early");
            now = MONDAY_9.minusHours(23);
            expect(desk.sendReminders() == 1 && desk.sendReminders() == 0, "exactly one reminder");
            expect(sent.get(0).patient().equals(MARC), "wrong patient reminded");
        });
        test("INV-1 a therapist has at most one appointment per slot", () -> {
            now = MONDAY_9.minusDays(3);
            FrontDesk desk = desk();
            desk.book(MARC, new Slot(LEA, MONDAY_9));
            refused(() -> desk.book(NINA, new Slot(LEA, MONDAY_9)));
        });
        test("INV-2 a patient is never in two appointments at the same time", () -> {
            now = MONDAY_9.minusDays(3);
            FrontDesk desk = desk();
            desk.book(MARC, new Slot(LEA, MONDAY_9));
            refused(() -> desk.book(MARC, new Slot(new Therapist("T2", "Tom"), MONDAY_9)));
        });

        if (!failures.isEmpty()) {
            failures.forEach(f -> System.out.println("FAIL " + f));
            System.exit(1);
        }
        System.out.println("all tests passed");
    }

    static void test(String name, Runnable body) {
        try { body.run(); System.out.println("ok   " + name); }
        catch (Throwable t) { failures.add(name + ": " + t); }
    }

    static void expect(boolean ok, String message) { if (!ok) throw new AssertionError(message); }

    static void refused(Runnable action) {
        try { action.run(); } catch (RuleBroken expected) { return; }
        throw new AssertionError("expected a refusal");
    }
}
