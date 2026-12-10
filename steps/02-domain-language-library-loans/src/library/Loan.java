package library;

import java.time.LocalDate;

/** A copy lent to a member until its due date (glossary: Loan). */
public final class Loan {
    static final int PERIOD_DAYS = 28; // REQ-2
    static final int MAX_RENEWALS = 2; // REQ-3

    private final Member member;
    private final Copy copy;
    private LocalDate dueDate;
    private int renewals;

    Loan(Member member, Copy copy, LocalDate start) {
        this.member = member;
        this.copy = copy;
        this.dueDate = start.plusDays(PERIOD_DAYS);
    }

    public Member member() { return member; }
    public Copy copy() { return copy; }
    public LocalDate dueDate() { return dueDate; }
    public int renewals() { return renewals; }

    void renew() {
        dueDate = dueDate.plusDays(PERIOD_DAYS);
        renewals++;
    }
}
