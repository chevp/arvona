# Trace

| Source | Code | Test or gate |
|---|---|---|
| REQ-1 valid IBAN, positive amount | `Iban`, `PaymentOrder` constructor | `REQ-1 ...` |
| REQ-2 four eyes above CHF 50,000 | `ApprovalAboveRappen`, `NeedsApproval`, `MarkExecuted` | `REQ-2 ...` |
| REQ-3 executed at most once per key | `TreasuryDesk.Submit` (ADR-001) | `REQ-3 ...`, `FIT-1` |
| REQ-4 audit trail | `AuditTrail.Record` in `Submit` and `Change` | `REQ-4 ...`, `FIT-2` |
| INV-1 executed at most once | `MarkExecuted` before `bank(order)` | `INV-1 ...`, `FIT-1` |
| INV-2 approver is not submitter | `PaymentOrder.Approve` | `INV-2 ...` |
| INV-3 status only forward | guards in `Approve`, `MarkExecuted`, `Reject` | `INV-3 ...` |
| R1 four eyes | REQ-2 | `REQ-2 ...`, `INV-2 ...` |
| R2 no account numbers in code | - | `decisions` check |
| R3 audit trail append-only | `AuditTrail` exposes no removal | `decisions` check |
| G1 reviewable files | all of `src/` | gate G1 |
| G3 fitness | - | `FIT-1`, `FIT-2`, `FIT-3` |
