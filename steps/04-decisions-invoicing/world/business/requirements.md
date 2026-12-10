# Invoicing - Schreinerei Holzwerk

A carpentry workshop writes its invoices with a spreadsheet today. Twice an
invoice number was used twice, and once the VAT was off by one Rappen,
which the tax office noticed.

## REQ-1: An invoice lists line items

- Each line item has a description, a quantity and a unit price
- The net amount of a line item is quantity times unit price

## REQ-2: VAT of 8.1 % on the net total, rounded to 5 Rappen

- The VAT is 8.1 % of the sum of all line items
- It is rounded commercially to the nearest 5 Rappen (Swiss cash rounding)
- The total is net amount plus VAT

## REQ-3: Invoice numbers are consecutive per year

- Numbers have the form `2026-0001`, `2026-0002`, ...
- The counter starts at 1 in every year

## REQ-4: A credit note reverses an invoice

- An issued invoice is never changed
- To correct it, a credit note is issued that names the invoice and
  reverses all of its amounts
