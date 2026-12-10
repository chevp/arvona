// The daily billing run: charges what is due through the card port.
import { type Subscriber, Subscription } from "../domain/subscription.ts";
import type { Plan } from "../domain/plan.ts";

export interface Cards {
  charge(subscriber: Subscriber, amountRappen: number, reference: string): boolean;
}

export class BillingRun {
  readonly subscriptions: Subscription[] = [];

  private readonly cards: Cards;

  constructor(cards: Cards) {
    this.cards = cards;
  }

  subscribe(subscriber: Subscriber, plan: Plan, today: number): Subscription {
    const subscription = new Subscription(subscriber, plan, today);
    this.subscriptions.push(subscription);
    return subscription;
  }

  run(today: number): void {
    for (const subscription of this.subscriptions) {
      const owed = subscription.dueToday(today);
      if (owed === null) continue;
      this.chargeNow(subscription, owed, today);
    }
  }

  /** CR-1: the upgrade is charged on the same day, and marks the new period as charged (INV-1). */
  upgrade(subscription: Subscription, today: number): number {
    const owed = subscription.upgrade(today);
    this.chargeNow(subscription, owed, today);
    return owed;
  }

  private chargeNow(subscription: Subscription, owed: number, today: number): void {
    const reference = `${subscription.subscriber.id}:${subscription.periodStart}`;
    if (this.cards.charge(subscription.subscriber, owed, reference)) subscription.charged();
    else subscription.chargeFailed(today);
  }
}
