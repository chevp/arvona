import java.time.LocalDate;
import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.List;
import library.Copy;
import library.Library;
import library.Loan;
import library.Member;
import library.Title;

/** Plain Java tests, no framework: every test is named after the requirement it proves. */
public class LibraryTest {
    static final List<String> failures = new ArrayList<>();
    static final LocalDate DAY = LocalDate.of(2026, 5, 4);
    static final Title STILLER = new Title("978-3-518-36605-1", "Stiller");
    static final Member ANNA = new Member("C-1001", "Anna");
    static final Member BEN = new Member("C-1002", "Ben");

    public static void main(String[] args) {
        test("REQ-1 a member has at most 5 loans at a time", () -> {
            Library library = new Library();
            for (int i = 0; i < 5; i++) library.lend(copy(i), ANNA, DAY);
            expectRefused(() -> library.lend(copy(5), ANNA, DAY));
        });
        test("REQ-2 a loan is due 28 days after it starts", () -> {
            Loan loan = new Library().lend(copy(0), ANNA, DAY);
            expect(loan.dueDate().equals(DAY.plusDays(28)), "due " + loan.dueDate());
        });
        test("REQ-3 a loan can be renewed twice", () -> {
            Library library = new Library();
            Loan loan = library.lend(copy(0), ANNA, DAY);
            library.renew(loan);
            library.renew(loan);
            expect(loan.dueDate().equals(DAY.plusDays(84)), "due " + loan.dueDate());
            expectRefused(() -> library.renew(loan));
        });
        test("REQ-3 no renewal while a hold waits", () -> {
            Library library = new Library();
            Loan loan = library.lend(copy(0), ANNA, DAY);
            library.placeHold(BEN, STILLER, LocalDateTime.of(2026, 5, 5, 10, 0));
            expectRefused(() -> library.renew(loan));
        });
        test("REQ-4 a returned copy goes to the oldest hold", () -> {
            Library library = new Library();
            Member cleo = new Member("C-1003", "Cleo");
            library.lend(copy(0), ANNA, DAY);
            library.placeHold(cleo, STILLER, LocalDateTime.of(2026, 5, 6, 9, 0));
            library.placeHold(BEN, STILLER, LocalDateTime.of(2026, 5, 5, 9, 0));
            expect(library.giveBack(copy(0)).orElseThrow().equals(BEN), "kept for the wrong member");
            expectRefused(() -> library.lend(copy(0), cleo, DAY));
            library.lend(copy(0), BEN, DAY);
        });

        if (!failures.isEmpty()) {
            failures.forEach(f -> System.out.println("FAIL " + f));
            System.exit(1);
        }
        System.out.println("all tests passed");
    }

    static Copy copy(int n) { return new Copy("B-" + n, STILLER); }

    static void test(String name, Runnable body) {
        try { body.run(); System.out.println("ok   " + name); }
        catch (Throwable t) { failures.add(name + ": " + t.getMessage()); }
    }

    static void expect(boolean ok, String message) { if (!ok) throw new AssertionError(message); }

    static void expectRefused(Runnable action) {
        try { action.run(); } catch (IllegalStateException refused) { return; }
        throw new AssertionError("expected a refusal");
    }
}
