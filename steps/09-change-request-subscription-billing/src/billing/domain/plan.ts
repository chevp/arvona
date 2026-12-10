// REQ-1: two plans. Prices in Rappen (ADR-001), periods in days (ADR-002).

export type Plan = { id: "monthly" | "yearly"; priceRappen: number; periodDays: number };

export const MONTHLY: Plan = { id: "monthly", priceRappen: 1_200, periodDays: 30 };
export const YEARLY: Plan = { id: "yearly", priceRappen: 12_000, periodDays: 365 };
