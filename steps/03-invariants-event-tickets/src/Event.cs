namespace Ticketing;

/// <summary>One performance at one date and time, with its seats and tickets (glossary: Event).</summary>
public sealed class Event
{
    public const int MaxTicketsPerAttendee = 4; // REQ-2
    public static readonly TimeSpan RefundUntilBeforeStart = TimeSpan.FromHours(48); // REQ-3

    private readonly List<Seat> seats;
    private readonly List<Ticket> tickets = [];

    public Event(string name, DateTimeOffset start, IEnumerable<Seat> seats)
    {
        Name = name;
        Start = start;
        this.seats = seats.ToList();
    }

    public string Name { get; }
    public DateTimeOffset Start { get; }
    public IReadOnlyList<Seat> Seats => seats;
    public IEnumerable<Ticket> ValidTickets => tickets.Where(t => !t.Refunded);
    public IEnumerable<Seat> FreeSeats => seats.Where(s => ValidTickets.All(t => t.Seat != s));
    public int RevenueRappen => ValidTickets.Sum(t => t.PriceRappen); // INV-4

    public static int PriceOf(Category category) => category switch // REQ-4
    {
        Category.A => 8900,
        Category.B => 5900,
        _ => throw new ArgumentOutOfRangeException(nameof(category)),
    };

    public Ticket Buy(Seat seat, Attendee attendee) // REQ-1
    {
        if (!seats.Contains(seat)) throw new Refused($"{seat.Label} is not a seat of {Name}");
        if (!FreeSeats.Contains(seat)) throw new Refused($"{seat.Label} is already sold"); // INV-1
        if (ValidTickets.Count(t => t.Attendee == attendee) >= MaxTicketsPerAttendee)
            throw new Refused($"{attendee.Name} already holds {MaxTicketsPerAttendee} tickets"); // REQ-2

        var ticket = new Ticket(Guid.NewGuid(), seat, attendee, PriceOf(seat.Category));
        tickets.Add(ticket);
        CheckInvariants();
        return ticket;
    }

    public int Refund(Ticket ticket, DateTimeOffset now) // REQ-3
    {
        if (!tickets.Contains(ticket) || ticket.Refunded) throw new Refused("not a valid ticket of this event");
        if (Start - now < RefundUntilBeforeStart) throw new Refused("refunds end 48 hours before the event");

        ticket.Refunded = true;
        CheckInvariants();
        return ticket.PriceRappen; // INV-3: exactly the price it was sold at
    }

    /// <summary>Every state change ends here: an invariant that does not hold is a bug, never a state.</summary>
    public void CheckInvariants()
    {
        var sold = ValidTickets.Select(t => t.Seat).ToList();
        if (sold.Count != sold.Distinct().Count())
            throw new InvalidOperationException("INV-1 broken: a seat is sold twice");
        if (sold.Count + FreeSeats.Count() != seats.Count)
            throw new InvalidOperationException("INV-2 broken: sold + free != capacity");
        if (RevenueRappen != ValidTickets.Sum(t => t.PriceRappen) || RevenueRappen < 0)
            throw new InvalidOperationException("INV-4 broken: revenue does not match valid tickets");
    }
}
