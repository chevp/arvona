// The only door into the ordering context (ADR-001).
import { findOrder, placeOrder, resetOrdering, subscribe } from "./ordering.ts";
import { totalRappen } from "./order.ts";

/** Published when an order is placed (ADR-002). Plain data: no prices are needed downstream. */
export type OrderPlaced = {
  orderNumber: number;
  address: string;
  lines: { sku: string; quantity: number; weightGrams: number }[];
};

export const ordering = {
  place: placeOrder,
  find: findOrder,
  total: (orderNumber: number) => {
    const order = findOrder(orderNumber);
    if (!order) throw new Error(`no order ${orderNumber}`);
    return totalRappen(order);
  },
  onOrderPlaced: (listener: (event: OrderPlaced) => void) => subscribe(listener),
  reset: resetOrdering,
};
