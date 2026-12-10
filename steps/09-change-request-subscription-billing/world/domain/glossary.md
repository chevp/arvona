# Glossary - billing

| Term | Meaning | In code | Avoid |
|---|---|---|---|
| **Subscriber** | the musician who pays | `Subscriber` | user, customer, member |
| **Plan** | monthly or yearly, with price and period length | `Plan` | tier, package |
| **Billing period** | the days one charge pays for | `period` | cycle, term |
| **Charge** | taking money from the subscriber's card | `charge` | debit, bill |
| **Proration** | crediting the unused days of a period when the plan changes (CR-1) | `proration`, `credit` | partial, refund |
| **Dunning** | trying a failed charge again on a fixed schedule | `dunning` | retry, reattempt |
| **Pause** | the state after dunning failed: no access, no charges | `paused` | suspend, freeze |
