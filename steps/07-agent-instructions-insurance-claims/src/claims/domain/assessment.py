"""Assessing a claim - a pure function of claim and tariff (ADR-001). See skills/assess-a-claim.md."""

from dataclasses import dataclass

from claims.domain.tariff import Tariff


@dataclass(frozen=True)
class Item:
    name: str
    category: str
    new_price: int  # Rappen
    age_months: int


@dataclass(frozen=True)
class Claim:
    number: str
    policyholder: str
    peril: str
    items: tuple
    sum_insured: int  # Rappen


@dataclass(frozen=True)
class Decision:
    kind: str  # "approved", "declined", "referred"
    payout: int  # Rappen; 0 unless approved
    assessed_value: int  # Rappen, before the deductible
    reason: str  # for the policyholder (INV-2)


def chf(rappen: int) -> str:
    return f"CHF {rappen // 100:,}".replace(",", "'") + (f".{rappen % 100:02d}" if rappen % 100 else "")


def current_value(item: Item, tariff: Tariff) -> int:
    """New price minus depreciation per full year, never below the floor (REQ-3)."""
    rate, floor = tariff.depreciation.get(item.category, tariff.depreciation["other"])
    years = item.age_months // 12
    percent = max(floor, 100 - years * rate)
    return item.new_price * percent // 100


def assess(claim: Claim, tariff: Tariff) -> Decision:
    if claim.peril not in tariff.covered_perils:  # REQ-1
        covered = ", ".join(sorted(tariff.covered_perils))
        return Decision("declined", 0, 0, f"Your policy covers damage by {covered}, not by {claim.peril}.")

    assessed = sum(current_value(i, tariff) for i in claim.items)
    if assessed > tariff.automatic_limit:  # REQ-4, rule R2
        return Decision("referred", 0, assessed,
                        f"An assessor will contact you: claims above {chf(tariff.automatic_limit)} are assessed personally.")

    payout = min(max(0, assessed - tariff.deductible), claim.sum_insured)  # REQ-2, INV-1
    if payout == 0:
        return Decision("declined", 0, assessed,
                        f"The current value of {chf(assessed)} is below the deductible of {chf(tariff.deductible)}.")
    return Decision("approved", payout, assessed,
                    f"We pay {chf(payout)}: the current value is {chf(assessed)}, minus the deductible of {chf(tariff.deductible)}.")
