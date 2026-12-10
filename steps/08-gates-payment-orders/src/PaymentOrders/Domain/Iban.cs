namespace PaymentOrders.Domain;

/// <summary>An IBAN checked with the ISO 13616 mod-97 checksum (REQ-1).</summary>
public sealed record Iban
{
    public string Value { get; }

    public Iban(string text)
    {
        var compact = text.Replace(" ", "").ToUpperInvariant();
        if (compact.Length < 15 || compact.Length > 34 || !IsValid(compact))
            throw new RuleBroken($"not a valid IBAN: {text}");
        Value = compact;
    }

    static bool IsValid(string iban)
    {
        var rearranged = iban[4..] + iban[..4];
        var remainder = 0;
        foreach (var c in rearranged)
        {
            var digits = char.IsLetter(c) ? (c - 'A' + 10).ToString() : c.ToString();
            foreach (var d in digits) remainder = (remainder * 10 + (d - '0')) % 97;
        }
        return remainder == 1;
    }
}

public sealed class RuleBroken(string reason) : Exception(reason);
