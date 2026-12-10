# Trace

| Source | Code | Test |
|---|---|---|
| REQ-1 covered perils | `COVERED_PERILS`, first branch of `assess` | `test_req_1_only_covered_perils_are_paid` |
| REQ-2 deductible | `DEDUCTIBLE`, `payout = ... - tariff.deductible` | `test_req_2_the_deductible_is_subtracted` |
| REQ-3 current value | `DEPRECIATION`, `current_value` - from `skills/assess-a-claim.md` | `test_req_3_items_are_paid_at_current_value` |
| REQ-4 large claims to an assessor | `AUTOMATIC_LIMIT`, `refer_to_assessor` | `test_req_4_large_claims_go_to_a_human_assessor` |
| INV-1 payout bounds | `min(max(0, ...), sum_insured)` | `test_inv_1_...` |
| INV-2 readable reason | `Decision.reason` in every branch | `test_inv_2_...` |
| INV-3 not decided twice | `ClaimsDesk.submit`, `AlreadyDecided` | `test_inv_3_...` |
| ADR-001 pure assessment | `assess(claim, tariff)` | `decisions` check |
| ADR-002 integers | Rappen and percent everywhere | `decisions` check |
| R1 no personal data in output | no `print`, no logging | `decisions` check |
| R2 a human decides large claims | `referred` branch | REQ-4 test |
| R3 tariff figures are business decisions | all figures in `tariff.py` | review |
