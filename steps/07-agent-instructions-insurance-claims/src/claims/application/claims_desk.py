"""The claims desk: takes claims, decides small ones, refers large ones to an assessor."""

from claims.domain.assessment import Claim, Decision, assess
from claims.domain.tariff import Tariff


class AlreadyDecided(Exception):
    pass


class ClaimsDesk:
    def __init__(self, tariff: Tariff | None = None):
        self.tariff = tariff or Tariff()
        self.decisions: dict[str, Decision] = {}
        self.for_assessor: list[tuple[Claim, Decision]] = []

    def submit(self, claim: Claim) -> Decision:
        if claim.number in self.decisions:  # INV-3
            raise AlreadyDecided(claim.number)
        decision = assess(claim, self.tariff)
        self.decisions[claim.number] = decision
        if decision.kind == "referred":
            self.refer_to_assessor(claim, decision)
        return decision

    def refer_to_assessor(self, claim: Claim, decision: Decision) -> None:
        self.for_assessor.append((claim, decision))  # rule R2
