// Ordering context: placing orders.
import { catalog } from "../catalog/api.ts";
import { type Customer, type Order, type OrderLine, shippingFeeFor } from "./order.ts";

type Listener = (event: { orderNumber: number; address: string; lines: { sku: string; quantity: number; weightGrams: number }[] }) => void;

const orders: Order[] = [];
const listeners: Listener[] = [];
let nextNumber = 1;

export function subscribe(listener: Listener): void {
  listeners.push(listener);
}

export function placeOrder(customer: Customer, wanted: { sku: string; quantity: number }[]): Order {
  const lines: OrderLine[] = wanted.map(({ sku, quantity }) => {
    const product = catalog.lookup(sku);
    if (!product) throw new Error(`no product ${sku}`);
    if (quantity < 1) throw new Error(`quantity of ${sku} must be at least 1`);
    return { sku, quantity, unitPriceRappen: product.priceRappen, weightGrams: product.weightGrams }; // REQ-1, REQ-4
  });
  const order: Order = { number: nextNumber++, customer, lines, shippingFee: shippingFeeFor(lines) };
  orders.push(order);
  const event = {
    orderNumber: order.number,
    address: customer.address,
    lines: lines.map(({ sku, quantity, weightGrams }) => ({ sku, quantity, weightGrams })),
  };
  listeners.forEach((listener) => listener(event)); // REQ-3, INV-2
  return structuredClone(order);
}

export function findOrder(number: number): Order | undefined {
  const order = orders.find((o) => o.number === number);
  return order && structuredClone(order);
}

export function resetOrdering(): void {
  orders.length = 0;
  listeners.length = 0;
  nextNumber = 1;
}
