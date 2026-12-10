// A subscription and the rules of its life: periods, dunning, pause, cancellation.
import { type Plan, YEARLY } from "./plan.ts";
import { upgradeCharge } from "./proration.ts";

export const DUNNING_DAYS = [1, 3, 7]; // REQ-3: days after the first failed charge

export type Subscriber = { id: string; name: string };
export type Status = "active" | "paused" | "cancelled";

export class Subscription {
  status: Status = "active";
  cancelAtPeriodEnd = false;
  firstFailureDay: number | null = null;
  failedAttempts = 0;
  readonly chargedPeriods = new Set<number>(); // INV-1

  readonly subscriber: Subscriber;
  plan: Plan;
  periodStart: number;

  constructor(subscriber: Subscriber, plan: Plan, periodStart: number) {
    this.subscriber = subscriber;
    this.plan = plan;
    this.periodStart = periodStart;
  }

  get periodEnd(): number {
    return this.periodStart + this.plan.periodDays;
  }

  /** What is owed today, or null. Advances to the next period when the old one is over. */
  dueToday(today: number): number | null {
    if (this.status !== "active") return null; // INV-3
    if (today >= this.periodEnd) {
      if (this.cancelAtPeriodEnd) {
        this.status = "cancelled"; // REQ-4
        return null;
      }
      this.periodStart = this.periodEnd;
      this.firstFailureDay = null;
      this.failedAttempts = 0;
    }
    if (this.chargedPeriods.has(this.periodStart)) return null; // INV-1
    if (this.firstFailureDay !== null) {
      const next = DUNNING_DAYS[this.failedAttempts - 1];
      if (next === undefined || today !== this.firstFailureDay + next) return null; // REQ-3
    }
    return this.plan.priceRappen;
  }

  charged(): void {
    this.chargedPeriods.add(this.periodStart);
    this.firstFailureDay = null;
    this.failedAttempts = 0;
  }

  chargeFailed(today: number): void {
    this.firstFailureDay ??= today;
    this.failedAttempts++;
    if (this.failedAttempts > DUNNING_DAYS.length) this.status = "paused"; // REQ-3
  }

  cancel(): void {
    this.cancelAtPeriodEnd = true; // REQ-4: runs until the end of the paid period
  }

  /** CR-1, REQ-2: the yearly period starts today; returns what is owed now. */
  upgrade(today: number): number {
    if (this.plan.id !== "monthly" || this.status !== "active") throw new Error("only an active monthly plan can be upgraded");
    const owed = upgradeCharge(this.plan, YEARLY, this.periodStart, today);
    this.plan = YEARLY;
    this.periodStart = today;
    return owed;
  }
}
