package library;

import java.time.LocalDate;
import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Optional;

/** The loan desk: lends, renews and takes back copies. */
public final class Library {
    static final int MAX_LOANS_PER_MEMBER = 5; // REQ-1

    private final List<Loan> loans = new ArrayList<>();
    private final List<Hold> holds = new ArrayList<>();
    private final Map<Copy, Member> keptForHold = new HashMap<>();

    public Loan lend(Copy copy, Member member, LocalDate today) {
        if (loansOf(member).size() >= MAX_LOANS_PER_MEMBER) {
            throw new IllegalStateException(member.name() + " already has " + MAX_LOANS_PER_MEMBER + " loans"); // REQ-1
        }
        Member keptFor = keptForHold.get(copy);
        if (keptFor != null && !keptFor.equals(member)) {
            throw new IllegalStateException(copy.barcode() + " is kept for a hold of " + keptFor.name()); // REQ-4
        }
        keptForHold.remove(copy);
        holds.removeIf(h -> h.member().equals(member) && h.title().equals(copy.title()));
        Loan loan = new Loan(member, copy, today); // REQ-2
        loans.add(loan);
        return loan;
    }

    public void renew(Loan loan) {
        if (loan.renewals() >= Loan.MAX_RENEWALS) {
            throw new IllegalStateException("a loan is renewed at most " + Loan.MAX_RENEWALS + " times"); // REQ-3
        }
        if (holds.stream().anyMatch(h -> h.title().equals(loan.copy().title()))) {
            throw new IllegalStateException("a hold waits on " + loan.copy().title().name()); // REQ-3
        }
        loan.renew();
    }

    public void placeHold(Member member, Title title, LocalDateTime at) {
        holds.add(new Hold(member, title, at));
    }

    /** Takes a copy back; returns the member it is now kept for, if a hold waits (REQ-4). */
    public Optional<Member> giveBack(Copy copy) {
        loans.removeIf(l -> l.copy().equals(copy));
        Optional<Hold> oldest = holds.stream()
                .filter(h -> h.title().equals(copy.title()))
                .min(Comparator.comparing(Hold::placedAt));
        oldest.ifPresent(h -> keptForHold.put(copy, h.member()));
        return oldest.map(Hold::member);
    }

    public List<Loan> loansOf(Member member) {
        return loans.stream().filter(l -> l.member().equals(member)).toList();
    }
}
