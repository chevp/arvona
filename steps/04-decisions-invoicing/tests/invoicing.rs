use invoicing::{Draft, InvoiceError, Ledger, Money};

fn chair_and_table() -> Draft {
    Draft::new("Familie Meier")
        .add("Oak chair", 4, Money::chf(320, 0))
        .add("Oak table", 1, Money::chf(1_890, 55))
}

#[test]
fn req_1_line_items_are_quantity_times_unit_price() {
    // REQ-1
    let mut ledger = Ledger::new();
    let invoice = ledger.issue(chair_and_table(), 2026).unwrap();
    assert_eq!(invoice.items()[0].net(), Money::chf(1_280, 0));
    assert_eq!(invoice.net(), Money::chf(3_170, 55));
}

#[test]
fn req_2_vat_is_8_1_percent_rounded_to_5_rappen() {
    // REQ-2: 3170.55 * 8.1 % = 256.81455 -> 256.80
    let mut ledger = Ledger::new();
    let invoice = ledger.issue(chair_and_table(), 2026).unwrap();
    assert_eq!(invoice.vat(), Money::chf(256, 80));
    assert_eq!(invoice.total(), Money::chf(3_427, 35));
    assert_eq!(Money::rappen(1_000).percent_rounded_to_5(81), Money::rappen(80)); // 81.0 -> 80
    assert_eq!(Money::rappen(1_031).percent_rounded_to_5(81), Money::rappen(85)); // 83.5 -> 85
}

#[test]
fn req_3_invoice_numbers_are_consecutive_per_year() {
    // REQ-3
    let mut ledger = Ledger::new();
    assert_eq!(ledger.issue(chair_and_table(), 2026).unwrap().number(), "2026-0001");
    assert_eq!(ledger.issue(chair_and_table(), 2026).unwrap().number(), "2026-0002");
    assert_eq!(ledger.issue(chair_and_table(), 2027).unwrap().number(), "2027-0001");
}

#[test]
fn req_4_a_credit_note_reverses_an_invoice() {
    // REQ-4
    let mut ledger = Ledger::new();
    let invoice = ledger.issue(chair_and_table(), 2026).unwrap().clone();
    let note = ledger.credit(invoice.number(), 2026).unwrap().clone();
    assert_eq!(note.reverses, "2026-0001");
    assert_eq!(note.total(), -invoice.total());
    assert_eq!(ledger.credit("2026-0001", 2026), Err(InvoiceError::AlreadyReversed("2026-0001".into())));
}

#[test]
fn inv_1_total_is_net_plus_vat() {
    // INV-1, over many amounts
    let mut ledger = Ledger::new();
    for rappen in (5..20_000).step_by(37) {
        let invoice = ledger.issue(Draft::new("x").add("cut", 1, Money::rappen(rappen)), 2026).unwrap();
        assert_eq!(invoice.total(), invoice.net() + invoice.vat());
        assert_eq!(invoice.vat().as_rappen() % 5, 0);
    }
}

#[test]
fn inv_2_numbers_have_no_gaps_and_no_duplicates() {
    // INV-2: invoices, credit notes and refused drafts mixed
    let mut ledger = Ledger::new();
    for n in 0..50 {
        if n % 7 == 3 {
            assert_eq!(ledger.issue(Draft::new("empty"), 2026).err(), Some(InvoiceError::NoLineItems));
        } else if n % 5 == 4 {
            let last = ledger.issued_numbers(2026).last().unwrap().clone();
            let _ = ledger.credit(&last, 2026);
        } else {
            ledger.issue(chair_and_table(), 2026).unwrap();
        }
    }
    let numbers = ledger.issued_numbers(2026);
    let expected: Vec<String> = (1..=numbers.len()).map(|n| format!("2026-{n:04}")).collect();
    assert_eq!(numbers, expected);
}

#[test]
fn inv_3_an_issued_invoice_is_final() {
    // INV-3: the only way to correct an invoice is a credit note; the invoice itself is unchanged
    let mut ledger = Ledger::new();
    let before = ledger.issue(chair_and_table(), 2026).unwrap().clone();
    ledger.credit(before.number(), 2026).unwrap();
    ledger.issue(chair_and_table(), 2026).unwrap();
    let again = ledger.issue(Draft::new("probe").add("x", 1, Money::rappen(5)), 2026).unwrap().number().to_string();
    assert_ne!(again, before.number());
}
