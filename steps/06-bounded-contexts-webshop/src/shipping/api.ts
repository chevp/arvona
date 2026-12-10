// The only door into the shipping context (ADR-001).
import { onOrderPlaced } from "./inbound.ts";
import { resetShipping, shipmentsFor } from "./shipment.ts";

export const shipping = {
  handleOrderPlaced: onOrderPlaced,
  shipmentsFor,
  reset: resetShipping,
};
