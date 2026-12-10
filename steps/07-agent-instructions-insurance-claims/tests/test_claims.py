import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from claims.application.claims_desk import AlreadyDecided, ClaimsDesk  # noqa: E402
from claims.domain.assessment import Claim, Item, assess, current_value  # noqa: E402
from claims.domain.tariff import Tariff  # noqa: E402

LAPTOP = Item("laptop", "electronics", 180_000, 27)  # CHF 1'800, 2 years 3 months
SOFA = Item("sofa", "furniture", 250_000, 140)  # 11 years -> floor 30 %


def claim(peril="fire", items=(LAPTOP,), number="C-1", sum_insured=8_000_000):
    return Claim(number, "Familie Keller", peril, tuple(items), sum_insured)


class Claims(unittest.TestCase):
    def test_req_1_only_covered_perils_are_paid(self):
        """REQ-1"""
        self.assertEqual(assess(claim("water"), Tariff()).kind, "approved")
        declined = assess(claim("storm"), Tariff())
        self.assertEqual(declined.kind, "declined")
        self.assertIn("storm", declined.reason)

    def test_req_2_the_deductible_is_subtracted(self):
        """REQ-2"""
        self.assertEqual(assess(claim(), Tariff()).payout, 108_000 - 20_000)
        small = assess(claim(items=[Item("mug", "other", 1_500, 3)]), Tariff())
        self.assertEqual((small.kind, small.payout), ("declined", 0))

    def test_req_3_items_are_paid_at_current_value(self):
        """REQ-3 - the worked example of skills/assess-a-claim.md"""
        self.assertEqual(current_value(LAPTOP, Tariff()), 108_000)
        self.assertEqual(current_value(SOFA, Tariff()), 75_000)
        self.assertEqual(current_value(Item("new tv", "electronics", 100_000, 11), Tariff()), 100_000)

    def test_req_4_large_claims_go_to_a_human_assessor(self):
        """REQ-4, rule R2"""
        desk = ClaimsDesk()
        big = claim(items=[Item("piano", "furniture", 2_000_000, 6)])
        decision = desk.submit(big)
        self.assertEqual((decision.kind, decision.payout), ("referred", 0))
        self.assertEqual(desk.for_assessor[0][0], big)

    def test_inv_1_payout_within_zero_and_sum_insured(self):
        """INV-1"""
        for value in range(0, 1_000_000, 7_919):
            d = assess(claim(items=[Item("x", "other", value, 0)], sum_insured=500_000), Tariff())
            self.assertTrue(0 <= d.payout <= 500_000)

    def test_inv_2_every_decision_has_a_readable_reason(self):
        """INV-2"""
        for c in [claim(), claim("storm"), claim(items=[Item("mug", "other", 1_500, 3)]),
                  claim(items=[Item("piano", "furniture", 2_000_000, 6)])]:
            reason = assess(c, Tariff()).reason
            self.assertGreater(len(reason.split()), 5)
            self.assertTrue(reason.endswith("."))

    def test_inv_3_a_decided_claim_is_not_decided_again(self):
        """INV-3"""
        desk = ClaimsDesk()
        desk.submit(claim())
        with self.assertRaises(AlreadyDecided):
            desk.submit(claim())


if __name__ == "__main__":
    unittest.main()
