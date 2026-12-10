# Glossary - one language per bounded context

The same thing has a different name and a different shape in each context.
A "product" in the catalogue has a description and a price; for shipping
only its weight matters, and it is part of a parcel. That is on purpose.

## Catalog

| Term | Meaning | In code | Avoid |
|---|---|---|---|
| **Product** | something the shop sells, with name, price and weight | `Product` | article, item |
| **SKU** | the stock keeping unit, the id of a product | `sku` | articleNumber |

## Ordering

| Term | Meaning | In code | Avoid |
|---|---|---|---|
| **Customer** | the person who places an order | `Customer` | user, client, buyer |
| **Order** | products a customer bought, with prices fixed at placing | `Order` | purchase, cart |
| **Order line** | one product of an order with quantity and fixed unit price | `OrderLine` | position, row |
| **Shipping fee** | what the customer pays for shipping | `shippingFee` | postage, deliveryCost |

## Shipping

| Term | Meaning | In code | Avoid |
|---|---|---|---|
| **Shipment** | everything sent for one order | `Shipment` | delivery, dispatch |
| **Parcel** | one box handed to the post, at most 30 kg | `Parcel` | package, box |
