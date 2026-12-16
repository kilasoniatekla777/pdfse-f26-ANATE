# Unit economics

Labels used in this file: **observed** (it happened and we counted it), **decided** (we chose it), **guessed** (nobody has seen it yet).

The customer who pays is the **salon**, monthly. Nail customers book for free.

## 1. What we believed (pause 1, pasted unchanged)

| | Our gut number |
|---|---|
| Cost to get one salon using it | [TK to paste from pause 1] |
| What a salon would pay per month | [TK to paste from pause 1] |
| How many months a salon would stay | [TK to paste from pause 1] |
| The one we were least sure of | [TK to paste from pause 1] |

## 2. What one active user cost us

| | Amount |
|---|---|
| Hours spent getting people to use it: field-week messages to 4 people, 5 Experiment 1 calls (Customer-11 twice, Customer-12, her coworker, Customer-07), the Salon-01 visit. Not tracked at the time; a rough estimate split evenly, 3 h each for TK, AK, GT | 9 hours x 15 GEL = 135 GEL |
| Cash spent: none. Vercel, Supabase and PostHog are on free plans | 0 GEL |
| **Total** | 135 GEL |
| People reached (given a working link on a call, Experiment 1, 11 to 16 Dec) | 4 customers, 0 salons |
| Active users (booked at least once, `customer_books_fitting_appointment` from `?src=call`) | 4 customers: IE-F598D6, IE-0425CD, IE-FF7D9D, IE-E73420 |
| **Cost per active user** | 135 divided by 4 = about 34 GEL per customer |

This is a cost per **customer**, and customers do not pay. The one who pays is the salon, and we have no active salon yet: the live page is a test salon with made-up data. We have talked to one real salon, Salon-01 ([note](../salon-conversations.md)). So every salon number below is decided or guessed.

## 3. Our inputs, labelled

| Input | Value | Label | If observed: how many, and when. If guessed: why this number |
|---|---|---|---|
| Reach: new salons per month | 4 | decided | Two of us visiting one salon each, every other week. We have done it once (Salon-01, 15 Dec). |
| Cost to reach one salon, GEL | 30 | observed | 2 person-hours x 15 GEL for Salon-01, 15 Dec. One salon only. |
| Activate: share who become active | 50 percent | guessed | Salon-01 showed interest but was not asked to start. Nobody has started. |
| Pay: share of active salons who pay | 25 percent | guessed | No salon has been asked to pay. |
| Price per month, GEL | 50 | decided | The price of one gel manicure on our own page: one extra customer a month pays for it. No salon has paid it. |
| Cost to serve one salon per month, GEL: hosting on free plans; about one hour of our time setting up services and answering questions, at 15 GEL | 15 | guessed | Not measured. We have never served a real salon for a month. |
| Leave: share of paying salons who leave each month | 10 percent | guessed | Our product is weeks old. Nobody has paid, so nobody has left. |

Guesses counted: 4 of 7. Two more (Reach, Price) are decisions nobody has tested.

## 4. One customer (one salon)

| Result | How | Value | Label |
|---|---|---|---|
| Margin per month | 50 minus 15 | 35 GEL | guessed (cost to serve) |
| Months a salon stays | 1 divided by 0.10 | 10 | guessed |
| Lifetime value (LTV) | 35 x 10 | 350 GEL | guessed |
| Cost per paying salon (CAC) | 30 divided by (0.5 x 0.25) | 240 GEL | guessed (Activate, Pay) |
| LTV to CAC | 350 divided by 240 | 1.46 to 1 | guessed |
| Payback, in months | 240 divided by 35 | 6.9 | guessed |

The same seven inputs are in the [12-month model](model-12-month.csv). At 4 salons a month, the running total is about 470 GEL down after twelve months, and turns upward only in month 11.

What changed from section 1, in one sentence: [TK: which gut number was furthest out, once section 1 is pasted]

## 5. The kill assumption

| The guess | Worst value we could plausibly see | LTV to CAC then |
|---|---|---|
| Pay: share of active salons who pay | 10 percent | 0.6 to 1 (CAC 600 GEL) |
| Leave | 25 percent a month: a salon tries it for about four months, then goes back to Instagram | 0.6 to 1 (LTV 140 GEL) |
| Cost to serve | 30 GEL, two hours a month per salon | 0.8 to 1 (LTV 200 GEL) |
| Activate | 25 percent, half as many start | 0.7 to 1 (CAC 480 GEL) |
| Cost to reach one salon | 60 GEL, twice the hours | 0.7 to 1 (CAC 480 GEL) |

Pay and Leave fall to the same ratio. Pay comes first: a salon has to pay before it can leave, and the pricing test can answer it this month.

**The business fails if:** salons that like IERI, like Salon-01, will not pay 50 GEL a month for it.
**We will know by:** the pricing test in `04-gtm/pricing-test.md`, before Lab 11.
**Who finds out:** GT
**Our counter-move, if we have one:** the first month free, then 50 GEL. No new code: we already count each salon's bookings, so at the end of the month we can show the salon how many customers came through IERI. The assumption it leaves us with: a salon that used IERI for a month pays for the second month.

## 6. The investor's three questions

| The cell they will push on | Our answer: "It is a guess. We find out by ___, by ___." |
|---|---|
| | |
| | |
| | |

Default alive or default dead, on today's costs and today's revenue: [one word, and the reason]
The question we could not answer in the lab: [write it, and who will find the answer]

## 7. One salary

One modest salary for a year: 18,000 GEL (1,500 a month, guessed). What one salon brings in a year, after the cost of serving it: 35 x 12 = 420 GEL. Salons needed to pay one person: 43. Salons like this that exist and that we can reach: [not counted yet].
