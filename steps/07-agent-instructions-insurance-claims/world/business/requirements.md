# Claims assessment - Helvetia Hausrat (fictional)

The claims department assesses about 40,000 household claims a year. Small,
clear claims should be decided automatically within minutes; everything
else goes to a human assessor with a prepared proposal.

## REQ-1: Only covered perils are paid

- Fire, water and theft are covered
- A claim for any other peril is declined with a reason the policyholder understands

## REQ-2: The deductible of CHF 200 is subtracted

- The payout is the assessed value minus CHF 200
- It is never negative

## REQ-3: Items are paid at their current value

- Each damaged item is valued at its current value, from its new price and
  age, according to the depreciation table of the tariff
  (see `skills/assess-a-claim.md` for how assessors apply it)

## REQ-4: Large claims go to a human assessor

- A claim whose assessed value is above CHF 10,000 is not decided automatically
- It goes to an assessor with the computed proposal attached
