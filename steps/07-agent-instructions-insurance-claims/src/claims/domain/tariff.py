"""The tariff: figures decided by product management (rule R3). Decision of 2026-07-15."""

from dataclasses import dataclass, field

DEDUCTIBLE = 20_000  # Rappen, REQ-2
AUTOMATIC_LIMIT = 1_000_000  # Rappen, REQ-4
COVERED_PERILS = frozenset({"fire", "water", "theft"})  # REQ-1

# REQ-3, see skills/assess-a-claim.md: category -> (percent lost per year, floor percent)
DEPRECIATION = {
    "electronics": (20, 10),
    "furniture": (10, 30),
    "clothing": (25, 10),
    "other": (10, 20),
}


@dataclass(frozen=True)
class Tariff:
    deductible: int = DEDUCTIBLE
    automatic_limit: int = AUTOMATIC_LIMIT
    covered_perils: frozenset = COVERED_PERILS
    depreciation: dict = field(default_factory=lambda: dict(DEPRECIATION))
