// CR-1, REQ-5: credit for the unused days of a period, rounded up (ADR-001).
import type { Plan } from "./plan.ts";

export function credit(oldPlan: Plan, periodStart: number, today: number): number {
  const used = today - periodStart;
  const unused = Math.max(0, oldPlan.periodDays - used);
  return Math.ceil((oldPlan.priceRappen * unused) / oldPlan.periodDays); // in favour of the subscriber
}

export function upgradeCharge(oldPlan: Plan, newPlan: Plan, periodStart: number, today: number): number {
  return Math.max(0, newPlan.priceRappen - credit(oldPlan, periodStart, today)); // INV-2
}
