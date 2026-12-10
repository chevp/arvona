// Composition root: wires the contexts together through their APIs. Belongs to no context.
import { catalog } from "./catalog/api.ts";
import { ordering } from "./ordering/api.ts";
import { shipping } from "./shipping/api.ts";

export function openShop() {
  catalog.clear();
  ordering.reset();
  shipping.reset();
  ordering.onOrderPlaced(shipping.handleOrderPlaced);
  return { catalog, ordering, shipping };
}
