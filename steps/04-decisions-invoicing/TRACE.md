# Trace

| Source | Code | Test |
|---|---|---|
| REQ-1 line items | `LineItem::net` | `req_1_line_items_are_quantity_times_unit_price` |
| REQ-2 VAT 8.1 %, rounded to 5 Rappen | `VAT_PER_MILLE`, `Money::percent_rounded_to_5` | `req_2_vat_is_8_1_percent_rounded_to_5_rappen` |
| REQ-3 consecutive numbers per year | `Ledger::next_number` | `req_3_invoice_numbers_are_consecutive_per_year` |
| REQ-4 credit note | `Ledger::credit`, `CreditNote` | `req_4_a_credit_note_reverses_an_invoice` |
| INV-1 total = net + VAT | `Invoice::total`, `CreditNote::total` | `inv_1_total_is_net_plus_vat` |
| INV-2 no gaps, no duplicates | `Ledger` owns the counters | `inv_2_numbers_have_no_gaps_and_no_duplicates` |
| INV-3 issued is final | `Invoice` fields private, no setters | `inv_3_an_issued_invoice_is_final` |
| ADR-001 money is integer Rappen | `Money(i64)`, 8.1 % as 81 per mille | `decisions` check |
| ADR-002 no panics in src/ | `Result<_, InvoiceError>` everywhere | `decisions` check |
| ADR-003 numbers from one sequence | `Ledger::issue`, year passed in | `decisions` check |
