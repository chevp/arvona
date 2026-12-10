// Shipping context: shipments and parcels.

export const MAX_PARCEL_GRAMS = 30_000; // REQ-3, INV-3

export type ShipmentRequest = { orderNumber: number; address: string; pieces: number[] }; // weights in grams
export type Parcel = { pieces: number[]; weightGrams: number };
export type Shipment = { orderNumber: number; address: string; parcels: Parcel[] };

const shipments: Shipment[] = [];

/** First fit decreasing: heaviest piece first, into the first parcel it fits. */
export function pack(request: ShipmentRequest): Shipment {
  const parcels: Parcel[] = [];
  for (const piece of [...request.pieces].sort((a, b) => b - a)) {
    if (piece > MAX_PARCEL_GRAMS) throw new Error(`a piece of ${piece} g cannot be sent by post`);
    const parcel = parcels.find((p) => p.weightGrams + piece <= MAX_PARCEL_GRAMS);
    if (parcel) {
      parcel.pieces.push(piece);
      parcel.weightGrams += piece;
    } else {
      parcels.push({ pieces: [piece], weightGrams: piece });
    }
  }
  const shipment = { orderNumber: request.orderNumber, address: request.address, parcels };
  shipments.push(shipment);
  return shipment;
}

export function shipmentsFor(orderNumber: number): Shipment[] {
  return shipments.filter((s) => s.orderNumber === orderNumber).map((s) => structuredClone(s));
}

export function resetShipping(): void {
  shipments.length = 0;
}
