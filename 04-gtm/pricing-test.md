# Pricing test

Sections 1 to 6 are committed before the first salon is asked. After the first ask they do not change.

## 1. Hypothesis

At least 2 of 5 nail salons we have talked to will give us a date in January 2027 when they will pay 50 GEL for their first month of IERI, within seven days of being asked.

## 2. The ask

The exact words, with the number in them (said in Georgian, in person or on the phone):

> "IERI costs 50 lari a month for your salon. That is one gel manicure: if it brings you one extra customer a month, it has paid for itself. We set up your page with your artists, services and hours this week, and your customers can book from 1 January. Which day in January will you pay the first 50 lari?"

Which kind of commitment this is: dated commitment. No money changes hands now. We write down the date the salon gives.

## 3. Who

Five salons, by code name.

| Code name | Where we know them from | Who asks, and how |
|---|---|---|
| Salon-01 | Talked to on 15 Dec ([note](salon-conversations.md)): 10 artists, double bookings, slow answers | TK and AK, in person |
| Salon-02 | [to name before the first ask] | |
| Salon-03 | [to name before the first ask] | |
| Salon-04 | [to name before the first ask] | |
| Salon-05 | [to name before the first ask] | |

## 4. What we count

A salon that names a day in January when it will pay 50 GEL. Nothing else. "Interesting", "maybe after the holidays", "send me the details" and "let me ask the owner" count as no.

## 5. Success and failure

Success: 2 or more of 5. Failure: 0 or 1. There is no between with five salons.

## 6. Decision rule

If it succeeds: the Pay row in the [model](financials/model-12-month.csv) changes from guessed to observed, with "n of 5, December" beside it. We set up those salons' pages and check in January whether they pay on the day they named.
If it fails: we do not lower the price. We go back to each salon that said no and ask one question: "What would you need to see before you pay for this?" Our first candidate for the next test is the counter-move in [unit economics](financials/unit-economics.md): the first month free, then 50 GEL, with that month's bookings shown to the salon.

## 7. What happened (filled in after each ask)

| Code name | Asked on (day of the week is enough) | What they did | Their words |
|---|---|---|---|
| Salon-01 | not yet asked | | |
| Salon-02 | not yet asked | | |
| Salon-03 | not yet asked | | |
| Salon-04 | not yet asked | | |
| Salon-05 | not yet asked | | |

Result against section 5: open, 0 asked. The `DECISIONS.md` line is added when it ends.
