namespace PaymentOrders.Domain;

public enum Status { Submitted, Approved, Executed, Rejected }

public sealed record Payee(string Name, Iban Iban);
public sealed record Submitter(string Name);
public sealed record Approver(string Name);
public sealed record IdempotencyKey(string Value);

/// <summary>The instruction to pay a payee an amount on a due date (glossary: Payment order).</summary>
public sealed class PaymentOrder
{
    public const long ApprovalAboveRappen = 5_000_000; // REQ-2, rule R1: CHF 50,000

    internal PaymentOrder(IdempotencyKey key, Payee payee, long amountRappen, DateOnly due, Submitter submitter)
    {
        if (amountRappen <= 0) throw new RuleBroken("the amount must be positive"); // REQ-1
        Key = key;
        Payee = payee;
        AmountRappen = amountRappen;
        Due = due;
        SubmittedBy = submitter;
    }

    public IdempotencyKey Key { get; }
    public Payee Payee { get; }
    public long AmountRappen { get; }
    public DateOnly Due { get; }
    public Submitter SubmittedBy { get; }
    public Approver? ApprovedBy { get; private set; }
    public Status Status { get; private set; } = Status.Submitted;
    public bool NeedsApproval => AmountRappen > ApprovalAboveRappen;

    internal void Approve(Approver approver)
    {
        if (Status != Status.Submitted) throw new RuleBroken($"cannot approve a payment order that is {Status}"); // INV-3
        if (approver.Name == SubmittedBy.Name) throw new RuleBroken("the submitter cannot approve their own payment order"); // INV-2
        ApprovedBy = approver;
        Status = Status.Approved;
    }

    internal void MarkExecuted()
    {
        var ready = Status == Status.Approved || (Status == Status.Submitted && !NeedsApproval); // REQ-2
        if (!ready) throw new RuleBroken($"cannot execute a payment order that is {Status}" + (NeedsApproval ? " and needs approval" : "")); // INV-1, INV-3
        Status = Status.Executed;
    }

    internal void Reject()
    {
        if (Status is Status.Executed or Status.Rejected) throw new RuleBroken($"cannot reject a payment order that is {Status}"); // INV-3
        Status = Status.Rejected;
    }
}
