# Experiment 1

Written before the first day, then frozen. The commit that adds this file is the freeze: after it, only the run log and the result sections change.

**The drop this is about:** between "named" and "link sent": 4 to 1 confirmed, and 0 bookings from any of the 4 (readout, section 3).

**Baseline, measured before any change:** field week 24 to 30 Nov: 4 people named, link sent as a WhatsApp message, 0 fitting bookings from them. Read from `ieri.appointments` (query in the readout, section 1). The only outside booking we have (Customer-11, 23 Nov) happened with a teammate next to her.

## The bet

| Part | Ours |
|---|---|
| Hypothesis | People don't book because a bare link in a message is easy to ignore; with a teammate on a call or next to them for the first open, they book. |
| Change | For 7 days, each of our 4 next people (readout, section 8) gets the link on a call or in person. The teammate stays on the line while they open it and tries nothing for them. The link ends in `?src=call` or `?src=inperson`. By hand, no code. |
| Metric | Of the 4 people, how many have a booking with `finishes_before_deadline` true within 3 days of the call. Read from `ieri.appointments` (rows whose phone is not one of ours) and checked against `customer_books_fitting_appointment` in PostHog with the internal filter on. |
| Success threshold | 3 or more of 4 book a fitting slot. |
| Failure threshold | 1 or fewer of 4 book a fitting slot. |
| Decision rule | Success: hand-over on a call becomes how we reach every new person, and we write it as a step in Sprint 3. Failure: delivery is not the problem; we look at the leave-by screen (S3b) and ask each person what stopped them, logged as interviews. Fewer than 4 people reached in the 7 days: run 7 more days and claim nothing. |

**Who runs it:** TK (Customer-11), AK (Customer-12 and her coworker), GT (Customer-07) · **Starts:** Sat 12 Dec · **Ends:** Fri 18 Dec

**What we will not change while it runs:** the salon page, the services, the booking flow. The only deploy allowed is Anano's deadline fix ([1b7d335](https://github.com/kilasoniatekla777/pdfse-f26-ANATE/commit/1b7d335)), and it goes live before day 1, so all 4 people see the same screen.

## Run log

One line each day it runs: what happened, any case that did not follow the plan.

- Fri 11 Dec (one day before the planned start): TK called Customer-11 at about 22:55 and sent the link with `?src=call`. She went through the screens without help and quickly, and said nothing was unclear. She could not book: at 22:55 there was no time left today (salon closes 23:30, 30 minutes' notice), and the app only books today. Her words, as noted by TK: "there is no time for today, I will do it another time." No booking. Does not count as a fail of the hand-over: she opened it and got to the times; the blocker was the "today only" limit.
- Fri 11 Dec, after that call: one change to the page, outside the plan. The privacy sentence for Milestone 2 now shows under the Book button (text only; no step, button or time changed). Every later call in this experiment sees it.
- Sat 12 Dec: no calls to the four people. AK did a team phone test (IE-8C025A), not counted.
- Sun 13 Dec: TK sent Customer-11 the same link (`?src=call`) again at about 18:45 and stayed on a call with her while she tried it. She booked at 18:49 without help and without questions: gel manicure 19:30 to 20:30, leave-by 22:00, fits (IE-F598D6, `finishes_before_deadline` true). Counts: 1 of 4.
- Sun 13 Dec: AK called Customer-12 (TK with her) and sent the link (`?src=call`) on the call. She booked at 18:51 without help and without problems: gel removal + gel manicure 20:30 to 21:45, leave-by 22:30, fits (IE-0425CD, `finishes_before_deadline` true). Counts: 2 of 4.
- Sun 13 Dec: AK called Customer-12's coworker (the referral from log 12, not interviewed yet; TK with her) and sent the link (`?src=call`) on the call. She booked at 18:53 without help and without questions: gel manicure 21:45 to 22:45, leave-by 23:00, fits (IE-FF7D9D, `finishes_before_deadline` true). Counts: 3 of 4.
- Mon 14 and Tue 15 Dec: no bookings in the database.
- Wed 16 Dec: GT called Customer-07 and sent the link on the call. She booked at 14:02: gel manicure 14:45 to 15:45, leave-by 17:00, fits (IE-E73420, `finishes_before_deadline` true). Counts: 4 of 4.

## Result (filled in when it ends, not before)
