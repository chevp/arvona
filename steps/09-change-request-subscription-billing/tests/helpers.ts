import { BillingRun, type Cards } from "../src/billing/application/billing-run.ts";

export const day = (iso: string) => Date.parse(iso + "T00:00:00Z") / 86_400_000;

export function fakeCards(failOn: (reference: string, attempt: number) => boolean = () => false) {
  const charges: { reference: string; amount: number }[] = [];
  const attempts = new Map<string, number>();
  const cards: Cards = {
    charge: (_subscriber, amount, reference) => {
      const n = (attempts.get(reference) ?? 0) + 1;
      attempts.set(reference, n);
      if (failOn(reference, n)) return false;
      charges.push({ reference, amount });
      return true;
    },
  };
  return { cards, charges, run: new BillingRun(cards) };
}

export const anna = { id: "S-1", name: "Anna" };
