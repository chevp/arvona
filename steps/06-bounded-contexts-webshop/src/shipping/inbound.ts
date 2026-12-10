// Anti-corruption layer (ADR-002): the only file of shipping that knows the shape of OrderPlaced.
import type { OrderPlaced } from "../ordering/api.ts";
import { pack, type ShipmentRequest } from "./shipment.ts";

export function toShipmentRequest(event: OrderPlaced): ShipmentRequest {
  return {
    orderNumber: event.orderNumber,
    address: event.address,
    pieces: event.lines.flatMap((l) => Array.from({ length: l.quantity }, () => l.weightGrams)),
  };
}

export function onOrderPlaced(event: OrderPlaced): void {
  pack(toShipmentRequest(event));
}
