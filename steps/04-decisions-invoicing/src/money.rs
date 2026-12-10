//! ADR-001: money is an integer number of Rappen.

use std::fmt;
use std::ops::{Add, Neg};

#[derive(Clone, Copy, Debug, PartialEq, Eq, PartialOrd, Ord, Default)]
pub struct Money(i64);

impl Money {
    pub const fn rappen(rappen: i64) -> Self {
        Money(rappen)
    }

    pub const fn chf(francs: i64, rappen: i64) -> Self {
        Money(francs * 100 + rappen)
    }

    pub const fn as_rappen(self) -> i64 {
        self.0
    }

    pub fn times(self, quantity: i64) -> Self {
        Money(self.0 * quantity)
    }

    /// `per_mille` of this amount, rounded half-up to 5 Rappen (REQ-2).
    /// The only place where money is rounded.
    pub fn percent_rounded_to_5(self, per_mille: i64) -> Self {
        let tenth_rappen = self.0 * per_mille; // amount * per_mille / 1000, kept exact for now
        let fives = (tenth_rappen.abs() + 2_500) / 5_000; // nearest multiple of 5 Rappen, half up
        Money(tenth_rappen.signum() * fives * 5)
    }
}

impl Add for Money {
    type Output = Money;
    fn add(self, other: Money) -> Money {
        Money(self.0 + other.0)
    }
}

impl Neg for Money {
    type Output = Money;
    fn neg(self) -> Money {
        Money(-self.0)
    }
}

impl fmt::Display for Money {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        let sign = if self.0 < 0 { "-" } else { "" };
        write!(f, "CHF {sign}{}.{:02}", self.0.abs() / 100, self.0.abs() % 100)
    }
}
