namespace Ticketing;

public enum Category { A, B }

public sealed record Seat(string Label, Category Category);

public sealed record Attendee(string Email, string Name);

/// <summary>The right of one attendee to one seat at one event (glossary: Ticket).</summary>
public sealed class Ticket
{
    internal Ticket(Guid id, Seat seat, Attendee attendee, int priceRappen)
    {
        Id = id;
        Seat = seat;
        Attendee = attendee;
        PriceRappen = priceRappen;
    }

    public Guid Id { get; }
    public Seat Seat { get; }
    public Attendee Attendee { get; }
    public int PriceRappen { get; } // INV-3: set once, never changed
    public bool Refunded { get; internal set; }
}

public sealed class Refused(string reason) : Exception(reason);
