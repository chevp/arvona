namespace PaymentOrders.Domain;

public sealed record AuditEntry(DateTimeOffset At, string Who, string Key, Status? From, Status To);

/// <summary>The append-only record of every status change (REQ-4, rule R3).</summary>
public sealed class AuditTrail
{
    private readonly List<AuditEntry> entries = [];

    public IReadOnlyList<AuditEntry> Entries => entries;

    public void Record(DateTimeOffset at, string who, IdempotencyKey key, Status? from, Status to) =>
        entries.Add(new AuditEntry(at, who, key.Value, from, to));
}
