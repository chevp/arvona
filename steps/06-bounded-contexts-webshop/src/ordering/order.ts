// Ordering context: orders with prices fixed at placing.

export type Customer = { email: string; name: string; address: string };

export type OrderLine = {
  sku: string;
  quantity: number;
  unitPriceRappen: number; // fixed when the order is placed (REQ-4)
  weightGrams: number;
};

export type Order = {
  number: number;
  customer: Customer;
  lines: OrderLine[];
  shippingFee: number;
};

export const FREE_SHIPPING_FROM_RAPPEN = 10_000; // REQ-2
export const SHIPPING_FEE_RAPPEN = 900; // REQ-2

export const goodsRappen = (lines: OrderLine[]) => lines.reduce((sum, l) => sum + l.quantity * l.unitPriceRappen, 0);

export const shippingFeeFor = (lines: OrderLine[]) =>
  goodsRappen(lines) >= FREE_SHIPPING_FROM_RAPPEN ? 0 : SHIPPING_FEE_RAPPEN;

export const totalRappen = (order: Order) => goodsRappen(order.lines) + order.shippingFee; // INV-1
