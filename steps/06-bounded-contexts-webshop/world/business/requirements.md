# Web shop - Bergwerk Outdoor

A small outdoor equipment shop sells online. Three people run it: one keeps
the catalogue, one handles orders and payments, one packs and ships. Each
wants to change their part without breaking the other two.

## REQ-1: A customer places an order for products of the catalogue

- Given products with a price in the catalogue
- When a customer orders some of them in quantities
- Then the order is placed with the current catalogue prices

## REQ-2: Shipping is free from CHF 100, otherwise CHF 9.00

- The shipping fee is CHF 0.00 if the goods of the order cost CHF 100.00 or more
- Otherwise it is CHF 9.00

## REQ-3: A placed order is packed into parcels of at most 30 kg

- When an order is placed, the shipping team gets a shipment for it
- The goods are packed into parcels of at most 30 kg each (postal limit)

## REQ-4: A price change does not touch placed orders

- Given an order is placed
- When the catalogue price of one of its products changes
- Then the order keeps the price it was placed with
