//! Drafts, invoices, credit notes and the ledger that issues them.

use std::collections::HashMap;

use crate::money::Money;

pub const VAT_PER_MILLE: i64 = 81; // REQ-2: 8.1 %

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct LineItem {
    pub description: String,
    pub quantity: i64,
    pub unit_price: Money,
}

impl LineItem {
    pub fn net(&self) -> Money {
        self.unit_price.times(self.quantity) // REQ-1
    }
}

/// An invoice before it is issued: no number yet, still changeable.
#[derive(Clone, Debug, Default)]
pub struct Draft {
    pub customer: String,
    pub items: Vec<LineItem>,
}

impl Draft {
    pub fn new(customer: &str) -> Self {
        Draft { customer: customer.to_string(), items: Vec::new() }
    }

    pub fn add(mut self, description: &str, quantity: i64, unit_price: Money) -> Self {
        self.items.push(LineItem { description: description.to_string(), quantity, unit_price });
        self
    }
}

/// An issued invoice. Its fields are private: nothing changes it after issue (INV-3).
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Invoice {
    number: String,
    customer: String,
    items: Vec<LineItem>,
    net: Money,
    vat: Money,
}

impl Invoice {
    pub fn number(&self) -> &str { &self.number }
    pub fn customer(&self) -> &str { &self.customer }
    pub fn items(&self) -> &[LineItem] { &self.items }
    pub fn net(&self) -> Money { self.net }
    pub fn vat(&self) -> Money { self.vat }
    pub fn total(&self) -> Money { self.net + self.vat } // INV-1
}

/// Reverses an issued invoice (REQ-4).
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct CreditNote {
    pub number: String,
    pub reverses: String,
    pub net: Money,
    pub vat: Money,
}

impl CreditNote {
    pub fn total(&self) -> Money { self.net + self.vat } // INV-1
}

#[derive(Debug, PartialEq, Eq)]
pub enum InvoiceError {
    NoLineItems,
    NotPositive(String),
    UnknownInvoice(String),
    AlreadyReversed(String),
}

/// Owns the number sequence (ADR-003) and every issued document.
#[derive(Default)]
pub struct Ledger {
    counters: HashMap<i32, u32>,
    invoices: Vec<Invoice>,
    credit_notes: Vec<CreditNote>,
}

impl Ledger {
    pub fn new() -> Self {
        Ledger::default()
    }

    fn next_number(&mut self, year: i32) -> String {
        let counter = self.counters.entry(year).or_insert(0);
        *counter += 1;
        format!("{year}-{:04}", *counter) // REQ-3, INV-2
    }

    pub fn issue(&mut self, draft: Draft, year: i32) -> Result<&Invoice, InvoiceError> {
        if draft.items.is_empty() {
            return Err(InvoiceError::NoLineItems);
        }
        if let Some(bad) = draft.items.iter().find(|i| i.quantity <= 0 || i.unit_price <= Money::rappen(0)) {
            return Err(InvoiceError::NotPositive(bad.description.clone()));
        }
        let net = draft.items.iter().map(LineItem::net).fold(Money::default(), |a, b| a + b);
        let vat = net.percent_rounded_to_5(VAT_PER_MILLE); // REQ-2
        let number = self.next_number(year);
        self.invoices.push(Invoice { number, customer: draft.customer, items: draft.items, net, vat });
        Ok(&self.invoices[self.invoices.len() - 1])
    }

    pub fn credit(&mut self, invoice_number: &str, year: i32) -> Result<&CreditNote, InvoiceError> {
        let invoice = self
            .invoices
            .iter()
            .find(|i| i.number == invoice_number)
            .ok_or_else(|| InvoiceError::UnknownInvoice(invoice_number.to_string()))?;
        if self.credit_notes.iter().any(|c| c.reverses == invoice_number) {
            return Err(InvoiceError::AlreadyReversed(invoice_number.to_string()));
        }
        let (net, vat) = (-invoice.net, -invoice.vat);
        let number = self.next_number(year);
        self.credit_notes.push(CreditNote { number, reverses: invoice_number.to_string(), net, vat });
        Ok(&self.credit_notes[self.credit_notes.len() - 1])
    }

    pub fn issued_numbers(&self, year: i32) -> Vec<String> {
        let prefix = format!("{year}-");
        let mut all: Vec<String> = self
            .invoices
            .iter()
            .map(|i| i.number.clone())
            .chain(self.credit_notes.iter().map(|c| c.number.clone()))
            .filter(|n| n.starts_with(&prefix))
            .collect();
        all.sort();
        all
    }
}
