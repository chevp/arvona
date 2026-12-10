# Glossary - invoicing in the workshop

| Term | Meaning | In code | Avoid |
|---|---|---|---|
| **Invoice** | a document that claims money from a customer | `Invoice` | bill, receipt |
| **Line item** | one position of an invoice: description, quantity, unit price | `LineItem` | row, position |
| **Net amount** | an amount before VAT | `net` | subtotal |
| **VAT** | value added tax, 8.1 % in Switzerland | `vat` | tax, mwst |
| **Credit note** | a document that reverses an issued invoice | `CreditNote` | refund, storno, cancellation |
| **Issue** | to give an invoice its number; from then on it is final | `issue` | finalize, commit |
