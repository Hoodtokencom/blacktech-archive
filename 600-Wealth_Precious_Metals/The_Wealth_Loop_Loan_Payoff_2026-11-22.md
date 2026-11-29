# The Wealth Loop — the loan, paid back

**Filed:** 2026-11-22 · Dewey 600 Wealth & Precious Metals
**Owner:** Derrell Black · Blacktech Solutions Corp.
**Tagline:** *one loop: nothing leaves the circle.*

## What this is

Two charts of the same mechanic: money is **recaptured** into a whole-life / IUL policy,
**borrowed against**, spent into an asset, and **the loan is paid back** — while the cash
value keeps climbing the whole time. The payback is not an afterthought. The payback *is*
the banking part.

- `The_Wealth_Loop_Loan_Payoff_2026-11-22.png` — **his real policy numbers**
- `The_Wealth_Loop_Four_Panel_2026-11-22.png` — the teaching sheet (one lap, the loan, loop vs. checking, the spread test)

## Chart 1 — real policy numbers (the one to show)

Source of truth: `/home/allenai/data/insurance/ffiul2_illustration.json`
Transamerica Financial Foundation IUL II · contract 6602297507 · face $110,000 · $8,518/yr for 7 years.

| year | cash value (current illustrated) | loan balance | yours, net of loan |
|---|---|---|---|
| 1 | $4,434 | — | $4,434 |
| 2 | $12,443 | — | $12,443 |
| 3 | $21,159 | $17,000 borrowed (80% LTV) | $4,159 |
| 4 | $30,362 | $13,600 | $16,762 |
| 5 | $40,154 | $10,200 | $29,954 |
| 6 | $50,549 | $6,800 | $43,749 |
| 7 | $61,563 | $3,400 | $58,163 |
| 8 | $73,279 | $0 — paid off | $73,279 |
| 9 | $85,690 | — | $85,690 |

- Solid gold = cash value, 4%/yr, untouched.
- Dotted red staircase = what is actually yours after the loan; **one step = one payment**.
- Red vertical drop at year 3 = the $17,000 loan being taken.
- Green dot at year 8 = payoff; the two lines become one.
- Grey dashed = guaranteed column floor (lower, non-illustrated).

## Chart 2 — the four panels

1. **One lap in dollars:** $12,000 income → $3,300 recaptured (27.5%) → $2,310 cash value credit after first-year cost → $1,848 loanable at 80% LTV → asset bought → $148 asset income back; $8,700 stays for living.
2. **The loan:** $15,000 against $19,000 cash value (79% LTV), $3,000/yr for 5 years, loan gone in year 7, cash value $19,000 → $23,116 while borrowed against.
3. **Loop vs. checking:** same $3,300/yr for 20 years = $93,637 at 4% cash value vs. $66,000 at 0% → **+$27,637**.
4. **The spread test:** $10,000 loan at 6% — asset at 4% = −$200/yr · 6% = $0 · 8% = +$200/yr · 10% = +$400/yr. The policy is the bank, not the yield.

## Why the payback is the banking part

- A policy loan is **not income** — it is a debt secured by your own cash value.
- **Repay it and capacity comes back:** every $1,000 repaid ≈ $800 you can borrow again (80% LTV). That is what makes REPEAT possible.
- **Carry it and interest eats cash value.** An unpaid loan plus interest can force the policy to lapse, and a lapse is a taxable event.
- **The death benefit is cut dollar-for-dollar** by whatever is still owed at death.
- Fast repayment keeps the interest cost small and puts the compounding back in your column.

## Assumptions printed on the sheets

4%/yr cash value growth · dividends excluded · loan interest charged separately and not repaid in these charts · loan principal stays a liability until repaid · cash value figures are the current illustrated column, not guaranteed.

## Reproduce

```
/tmp/mplenv/bin/python /home/allenai/scripts/make_cv_loan_payback_real.py   # chart 1
/tmp/mplenv/bin/python /home/allenai/scripts/make_wealth_loop_graph.py      # chart 2
```
Outputs land in `/home/allenai/diagrams/`.

## Three R's

**RECAPTURE → RECYCLE → REPEAT** (Redeploy is the accepted alternative third R).
