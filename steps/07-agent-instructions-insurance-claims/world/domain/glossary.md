# Glossary - household claims

| Term | Meaning | In code | Avoid |
|---|---|---|---|
| **Policyholder** | the person insured by the policy | `Policyholder` | customer, client, user |
| **Claim** | a policyholder's request to be paid for one damage event | `Claim` | ticket, case |
| **Peril** | what caused the damage: fire, water, theft, ... | `Peril` | risk, cause |
| **Item** | one damaged object, with new price and age | `Item` | article, thing |
| **Current value** | what an item is worth today (Zeitwert) | `current_value` | depreciated, timevalue |
| **Deductible** | the part of every claim the policyholder carries | `DEDUCTIBLE` | excess, franchise |
| **Payout** | what the insurer pays for a claim | `payout` | refund, compensation |
| **Decision** | approved, declined, or referred to an assessor - always with a reason | `Decision` | verdict, outcome |
| **Assessor** | a human claims expert | `Assessor`, `refer_to_assessor` | agent, adjuster, reviewer |
