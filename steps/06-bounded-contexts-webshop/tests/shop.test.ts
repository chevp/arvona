import { test } from "node:test";
import assert from "node:assert/strict";
import { openShop } from "../src/shop.ts";

const anna = { email: "anna@example.org", name: "Anna", address: "Bergstrasse 1, 3800 Interlaken" };

function stockedShop() {
  const shop = openShop();
  shop.catalog.add({ sku: "TENT-2", name: "Tent for two", priceRappen: 24_900, weightGrams: 3_200 });
  shop.catalog.add({ sku: "STOVE", name: "Gas stove", priceRappen: 4_500, weightGrams: 400 });
  shop.catalog.add({ sku: "ANVIL", name: "Camp anvil", priceRappen: 3_000, weightGrams: 12_000 });
  return shop;
}

test("REQ-1 a customer places an order for products of the catalogue", () => {
  const shop = stockedShop();
  const order = shop.ordering.place(anna, [{ sku: "STOVE", quantity: 2 }]);
  assert.equal(order.lines[0].unitPriceRappen, 4_500);
  assert.throws(() => shop.ordering.place(anna, [{ sku: "NOPE", quantity: 1 }]));
});

test("REQ-2 shipping is free from CHF 100, otherwise CHF 9.00", () => {
  const shop = stockedShop();
  assert.equal(shop.ordering.place(anna, [{ sku: "STOVE", quantity: 1 }]).shippingFee, 900);
  assert.equal(shop.ordering.place(anna, [{ sku: "TENT-2", quantity: 1 }]).shippingFee, 0);
});

test("REQ-3 a placed order is packed into parcels of at most 30 kg", () => {
  const shop = stockedShop();
  const order = shop.ordering.place(anna, [{ sku: "ANVIL", quantity: 3 }, { sku: "STOVE", quantity: 2 }]);
  const [shipment] = shop.shipping.shipmentsFor(order.number);
  assert.equal(shipment.parcels.length, 2);
});

test("REQ-4 a price change does not touch placed orders", () => {
  const shop = stockedShop();
  const order = shop.ordering.place(anna, [{ sku: "STOVE", quantity: 1 }]);
  shop.catalog.changePrice("STOVE", 9_900);
  assert.equal(shop.ordering.find(order.number)?.lines[0].unitPriceRappen, 4_500);
});

test("INV-1 the total of an order is its lines plus its shipping fee", () => {
  const shop = stockedShop();
  const order = shop.ordering.place(anna, [{ sku: "STOVE", quantity: 1 }, { sku: "ANVIL", quantity: 1 }]);
  assert.equal(shop.ordering.total(order.number), 4_500 + 3_000 + 900);
});

test("INV-2 INV-3 every placed order has one shipment, no parcel over 30 kg", () => {
  const shop = stockedShop();
  const skus = ["TENT-2", "STOVE", "ANVIL"];
  for (let n = 1; n <= 40; n++) {
    const wanted = skus.map((sku, i) => ({ sku, quantity: 1 + ((n * (i + 3)) % 4) }));
    const order = shop.ordering.place(anna, wanted);
    const shipments = shop.shipping.shipmentsFor(order.number);
    assert.equal(shipments.length, 1, "INV-2");
    for (const parcel of shipments[0].parcels) assert.ok(parcel.weightGrams <= 30_000, "INV-3");
  }
});
