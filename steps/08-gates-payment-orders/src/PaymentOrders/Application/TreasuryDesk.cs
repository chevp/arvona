using PaymentOrders.Domain;

namespace PaymentOrders.Application;

/// <summary>Submit, approve, execute and reject payment orders. Every change goes to the audit trail.</summary>
public sealed class TreasuryDesk(Func<DateTimeOffset> now, Action<PaymentOrder> bank)
{
    private readonly Dictionary<IdempotencyKey, PaymentOrder> orders = [];

    public AuditTrail Audit { get; } = new();

    public PaymentOrder Submit(IdempotencyKey key, Payee payee, long amountRappen, DateOnly due, Submitter submitter)
    {
        if (orders.TryGetValue(key, out var existing)) return existing; // REQ-3, ADR-001
        var order = new PaymentOrder(key, payee, amountRappen, due, submitter);
        orders[key] = order;
        Audit.Record(now(), submitter.Name, key, null, Status.Submitted); // REQ-4
        return order;
    }

    public void Approve(PaymentOrder order, Approver approver) =>
        Change(order, approver.Name, () => order.Approve(approver));

    public void Execute(PaymentOrder order, string who)
    {
        Change(order, who, order.MarkExecuted); // throws before the bank sees anything (INV-1)
        bank(order);
    }

    public void Reject(PaymentOrder order, string who) => Change(order, who, order.Reject);

    private void Change(PaymentOrder order, string who, Action change)
    {
        var from = order.Status;
        change();
        Audit.Record(now(), who, order.Key, from, order.Status); // REQ-4
    }
}
