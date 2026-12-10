# Trace

| Source | Context | Code | Test |
|---|---|---|---|
| REQ-1 place an order | ordering -> catalog | `placeOrder`, `catalog.lookup` | `REQ-1 ...` |
| REQ-2 shipping fee | ordering | `shippingFeeFor`, `FREE_SHIPPING_FROM_RAPPEN` | `REQ-2 ...` |
| REQ-3 parcels of at most 30 kg | shipping | `OrderPlaced` -> `inbound.ts` -> `pack` | `REQ-3 ...` |
| REQ-4 price change does not touch orders | ordering | `OrderLine.unitPriceRappen` copied at placing; catalog returns copies | `REQ-4 ...` |
| INV-1 total | ordering | `totalRappen` | `INV-1 ...` |
| INV-2 one shipment per order | ordering -> shipping | event published once per `placeOrder` | `INV-2 INV-3 ...` |
| INV-3 parcel <= 30 kg | shipping | `MAX_PARCEL_GRAMS`, `pack` | `INV-2 INV-3 ...` |
| ADR-001 only through the API | all | `*/api.ts` | `contexts` check |
| ADR-002 event + translation | shipping | `inbound.ts` | `decisions` check (no price in shipping) |
