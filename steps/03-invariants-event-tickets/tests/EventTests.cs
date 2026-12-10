namespace Ticketing.Tests;

/// <summary>Plain tests, no framework. Invariant tests run thousands of random operations.</summary>
public static class EventTests
{
    static readonly DateTimeOffset Start = new(2026, 12, 31, 19, 30, 0, TimeSpan.FromHours(1));
    static readonly Attendee Anna = new("anna@example.org", "Anna");
    static readonly Attendee Ben = new("ben@example.org", "Ben");

    static Event NewYearsConcert() => new("New Year's Concert", Start,
        Enumerable.Range(1, 12).Select(n => new Seat($"C-{n}", n <= 4 ? Category.A : Category.B)));

    public static int Main()
    {
        var failures = new List<string>();
        void Test(string name, Action body)
        {
            try { body(); Console.WriteLine($"ok   {name}"); }
            catch (Exception e) { failures.Add($"{name}: {e.Message}"); }
        }

        Test("REQ-1 an attendee buys a ticket for a free seat", () =>
        {
            var ev = NewYearsConcert();
            var ticket = ev.Buy(ev.Seats[0], Anna);
            Expect(ticket.Attendee == Anna && ticket.PriceRappen == 8900, "wrong ticket");
        });
        Test("REQ-2 at most 4 tickets per attendee and event", () =>
        {
            var ev = NewYearsConcert();
            for (var i = 0; i < 4; i++) ev.Buy(ev.Seats[i], Anna);
            ExpectRefused(() => ev.Buy(ev.Seats[4], Anna));
        });
        Test("REQ-3 refunds until 48 hours before the event", () =>
        {
            var ev = NewYearsConcert();
            var early = ev.Buy(ev.Seats[0], Anna);
            var late = ev.Buy(ev.Seats[1], Anna);
            Expect(ev.Refund(early, Start.AddHours(-48)) == 8900, "wrong refund");
            ExpectRefused(() => ev.Refund(late, Start.AddHours(-47)));
            Expect(ev.FreeSeats.Contains(ev.Seats[0]), "seat not free again");
        });
        Test("REQ-4 two price categories", () =>
        {
            Expect(Event.PriceOf(Category.A) == 8900 && Event.PriceOf(Category.B) == 5900, "wrong prices");
        });
        Test("INV-1 INV-2 INV-4 hold after 5000 random purchases and refunds", () => RandomOperations(5000, seed: 7));
        Test("INV-1 the same seat cannot be sold twice", () =>
        {
            var ev = NewYearsConcert();
            ev.Buy(ev.Seats[11], Anna);
            ExpectRefused(() => ev.Buy(ev.Seats[11], Ben));
        });
        Test("INV-3 a refund pays back the price the ticket was sold at", () =>
        {
            var ev = NewYearsConcert();
            var tickets = ev.Seats.Take(4).Select(s => ev.Buy(s, Ben)).ToList();
            Expect(tickets.Sum(t => ev.Refund(t, Start.AddDays(-10))) == 4 * 8900, "refund differs from price");
        });

        failures.ForEach(f => Console.WriteLine($"FAIL {f}"));
        return failures.Count == 0 ? 0 : 1;
    }

    /// <summary>Random sequences of buy and refund: whatever happens, the invariants must hold.</summary>
    static void RandomOperations(int steps, int seed)
    {
        var random = new Random(seed);
        var ev = NewYearsConcert();
        var attendees = Enumerable.Range(0, 5).Select(i => new Attendee($"a{i}@example.org", $"A{i}")).ToList();
        var bought = new List<Ticket>();
        for (var i = 0; i < steps; i++)
        {
            try
            {
                if (random.Next(3) > 0)
                    bought.Add(ev.Buy(ev.Seats[random.Next(ev.Seats.Count)], attendees[random.Next(attendees.Count)]));
                else if (bought.Count > 0)
                    ev.Refund(bought[random.Next(bought.Count)], Start.AddDays(-random.Next(0, 5)));
            }
            catch (Refused) { /* a refused action is fine; a broken invariant is a bug */ }
            ev.CheckInvariants();
        }
    }

    static void Expect(bool ok, string message) { if (!ok) throw new Exception(message); }

    static void ExpectRefused(Action action)
    {
        try { action(); } catch (Refused) { return; }
        throw new Exception("expected a refusal");
    }
}
