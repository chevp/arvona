using System.Diagnostics;
using PaymentOrders.Application;
using PaymentOrders.Domain;

namespace PaymentOrders.Tests;

/// <summary>REQ and INV tests, and the fitness functions (FIT) that gate G3 runs on their own.</summary>
public static class PaymentTests
{
    // published example IBANs, not real accounts (rule R2)
    static readonly Payee Steel = new("Stahl Huber AG", new Iban("CH93 0076 2011 6238 5295 7"));
    static readonly Submitter Sara = new("Sara");
    static readonly DateOnly Due = new(2026, 10, 30);
    static int executed;

    static TreasuryDesk Desk()
    {
        executed = 0;
        var clock = new DateTimeOffset(2026, 10, 1, 8, 0, 0, TimeSpan.Zero);
        return new TreasuryDesk(() => clock = clock.AddSeconds(1), _ => executed++);
    }

    public static int Main(string[] args)
    {
        var only = args.FirstOrDefault();
        var failures = new List<string>();
        void Test(string name, Action body)
        {
            if (only != null && !name.StartsWith(only)) return;
            try { body(); Console.WriteLine($"ok   {name}"); }
            catch (Exception e) { failures.Add($"{name}: {e.Message}"); }
        }

        Test("REQ-1 a payment order names a valid IBAN and a positive amount", () =>
        {
            Refused(() => new Iban("CH93 0076 2011 6238 5295 8"));
            Refused(() => Desk().Submit(new("bad"), Steel, 0, Due, Sara));
        });
        Test("REQ-2 above CHF 50,000 a second person approves first", () =>
        {
            var desk = Desk();
            var big = desk.Submit(new("INV-77"), Steel, 5_000_001, Due, Sara);
            Refused(() => desk.Execute(big, "Sara"));
            desk.Approve(big, new Approver("Marco"));
            desk.Execute(big, "Marco");
            var small = desk.Submit(new("INV-78"), Steel, 5_000_000, Due, Sara);
            desk.Execute(small, "Sara");
            Expect(executed == 2, "two executions expected");
        });
        Test("REQ-3 the same idempotency key executes nothing twice", () =>
        {
            var desk = Desk();
            var first = desk.Submit(new("FILE-3:L12"), Steel, 120_000, Due, Sara);
            var again = desk.Submit(new("FILE-3:L12"), Steel, 120_000, Due, Sara);
            Expect(ReferenceEquals(first, again), "a second payment order was created");
        });
        Test("REQ-4 every status change is in the audit trail", () =>
        {
            var desk = Desk();
            var order = desk.Submit(new("INV-80"), Steel, 7_000_000, Due, Sara);
            desk.Approve(order, new Approver("Marco"));
            desk.Execute(order, "Marco");
            var trail = desk.Audit.Entries.Select(e => $"{e.Who}:{e.From}->{e.To}");
            Expect(string.Join(" ", trail) == "Sara:->Submitted Marco:Submitted->Approved Marco:Approved->Executed", string.Join(" ", trail));
        });
        Test("INV-1 a payment order is executed at most once", () =>
        {
            var desk = Desk();
            var order = desk.Submit(new("INV-81"), Steel, 1_000, Due, Sara);
            desk.Execute(order, "Sara");
            Refused(() => desk.Execute(order, "Sara"));
            Expect(executed == 1, "executed twice");
        });
        Test("INV-2 the approver is never the submitter", () =>
        {
            var desk = Desk();
            var order = desk.Submit(new("INV-82"), Steel, 9_000_000, Due, Sara);
            Refused(() => desk.Approve(order, new Approver("Sara")));
        });
        Test("INV-3 status only moves forward", () =>
        {
            var desk = Desk();
            var order = desk.Submit(new("INV-83"), Steel, 1_000, Due, Sara);
            desk.Execute(order, "Sara");
            Refused(() => desk.Reject(order, "Sara"));
        });
        Test("FIT-1 idempotency: 5000 submissions with duplicates, each key executed once", () =>
        {
            var desk = Desk();
            var random = new Random(11);
            for (var i = 0; i < 5000; i++)
            {
                var order = desk.Submit(new($"K{random.Next(800)}"), Steel, 1_000 + random.Next(9_000), Due, Sara);
                if (order.Status == Status.Submitted) desk.Execute(order, "Sara");
            }
            var keys = desk.Audit.Entries.Where(e => e.To == Status.Executed).Select(e => e.Key).ToList();
            Expect(keys.Count == keys.Distinct().Count() && executed == keys.Count, "a key was executed twice");
        });
        Test("FIT-2 audit completeness: every change of 2000 random operations is recorded", () =>
        {
            var desk = Desk();
            var random = new Random(5);
            var changes = 0;
            var orders = new List<PaymentOrder>();
            for (var i = 0; i < 2000; i++)
            {
                try
                {
                    switch (random.Next(4))
                    {
                        case 0: orders.Add(desk.Submit(new($"A{i}"), Steel, random.Next(1, 9_000_000), Due, Sara)); changes++; break;
                        case 1 when orders.Count > 0: desk.Approve(orders[random.Next(orders.Count)], new Approver("Marco")); changes++; break;
                        case 2 when orders.Count > 0: desk.Execute(orders[random.Next(orders.Count)], "Marco"); changes++; break;
                        case 3 when orders.Count > 0: desk.Reject(orders[random.Next(orders.Count)], "Marco"); changes++; break;
                    }
                }
                catch (RuleBroken) { }
            }
            Expect(desk.Audit.Entries.Count == changes, $"{changes} changes, {desk.Audit.Entries.Count} audit entries");
        });
        Test("FIT-3 speed: 20000 payment orders in under 2 seconds", () =>
        {
            var desk = Desk();
            var watch = Stopwatch.StartNew();
            for (var i = 0; i < 20_000; i++) desk.Execute(desk.Submit(new($"S{i}"), Steel, 1_000, Due, Sara), "Sara");
            Expect(watch.ElapsedMilliseconds < 2000, $"took {watch.ElapsedMilliseconds} ms");
        });

        failures.ForEach(f => Console.WriteLine($"FAIL {f}"));
        return failures.Count == 0 ? 0 : 1;
    }

    static void Expect(bool ok, string message) { if (!ok) throw new Exception(message); }

    static void Refused(Action action)
    {
        try { action(); } catch (RuleBroken) { return; }
        throw new Exception("expected a refusal");
    }
}
