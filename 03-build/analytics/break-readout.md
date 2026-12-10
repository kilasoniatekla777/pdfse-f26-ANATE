# Field-week readout

The field week ran from Lab 7 (Mon 23 Nov) to Lab 8 (Mon 30 Nov). Counts only, no percentages: our numbers are too small for them.

**Our state:** B: live, nobody came. The product was live all week, but no real person booked through it. One real person (Customer-11) booked once on 23 Nov, right after her interview, before the field week started.

## 1. Is it real?

The pipe works: the gate reconcile on 23 Nov matched (PostHog 4 = database 4, see `event-schema.md`). For the field week itself:

| Source | Count of `customer_books_fitting_appointment` | Window | How it was counted |
|---|---|---|---|
| Database | 9 rows: 4 from AK's phone walks on 23 Nov (18:25 to 18:45) and 5 on 27 Nov (00:19 to 00:43); none from a person outside the team | 23 Nov 18:15 to 30 Nov 23:59 (Tbilisi) | `select count(*) from ieri.appointments where "createdAt" >= '2026-11-23 14:15' and "createdAt" < '2026-11-30 20:00';` |
| PostHog | Not read for this window yet (PostHog was logged out when this was written). The dashboard tile includes AK's tests, see Match | same | Trends insight on the dashboard, internal filter on |

**Match:** All 9 rows are team tests: the 4 on 23 Nov are AK's S3 and S3b walks (IE-20D039, IE-1C90D0, IE-FEE0ED, IE-533895), and the 5 on 27 Nov are AK's follow-up phone tests ([ship-week-review](../../members/xranano/ship-week-review.md)). So the real-person count is 0 in the database. AK's phone was never opened with `?team=1`, so PostHog's internal filter does not catch her events: the dashboard tile shows them as real people. That is a gap in our filter, and it goes on the plan (section 7).

## 2. Prediction against reality

**Our prediction, pasted from `sprint-2.md` exactly as committed:** "By Lab 8: 2 `customer_books_fitting_appointment` events from real people, not our team, with `finishes_before_deadline` true. Also: 3 of our 4 people open the link (`customer_opens_salon_page`)." **We are wrong if:** "0 real people book a slot that fits."

| What we predicted | Predicted | Real |
|---|---|---|
| Fitting bookings from real people | 2 | 0 |
| Of our 4 people, how many open the link | 3 | not known: no booking, and no open we can tie to one of the 4 |

**Did "we are wrong if" fire?** Yes. 0 real people booked a slot that fits.

## 3. Where people stop

We have no real events, so this is the field table from `sprint-2.md`, not PostHog.

| Step | Count, real people only |
|---|---|
| Named in the field table | 4 (Customer-07, 08, 10, 11) |
| Link sent | 1 confirmed (Customer-11, by TK). GT's three messages to 07, 08 and 10 are not confirmed as sent |
| Opened the link (`customer_opens_salon_page`) | 0 that we can tie to one of the 4 |
| Booked (`customer_books_fitting_appointment`) | 0 |

**Widest drop:** between "named" and "link sent": 4 to 1 confirmed.

## 4. Who is standing at the drop

**The actor:** our team. The link did not reach three of the four people, or we cannot show that it did.

| Person (code name) | What reached them | What they did | What they did not do |
|---|---|---|---|
| Customer-11 (log 11) | WhatsApp message with the live link, from TK | Had already booked once on 23 Nov right after the interview (IE-3F9648), with the wrong deadline saved by the old time picker | Did not book again in the field week |
| Customer-07 (log 07) | Planned: WhatsApp from GT on Thu 26 Nov; not confirmed | Nothing we can see | Did not open or book |
| Customer-08 (log 08) | Planned: WhatsApp from GT on Thu 26 Nov; not confirmed | Nothing we can see | Did not open or book |
| Customer-10 (log 10) | Planned: call then WhatsApp from GT on Thu 26 Nov; not confirmed | Nothing we can see | Did not open or book |

**One count that sizes the drop:** 0 bookings from outside the team between 24 and 30 Nov, from the database query in section 1. The only outside booking we have is Customer-11's, made with TK next to her (23 Nov, 17:44).

Two more things the week showed, both from our own walks, not from real people:
- The leave-by screen failed on the phone four times in a row (time picker, dropdown, buttons, then AK picking 19:15 when told 22:00). This is the same step where Customer-11's booking went wrong.
- Booking a slot marked "ends too late" was still possible until Anano's fix ([1b7d335](https://github.com/kilasoniatekla777/pdfse-f26-ANATE/commit/1b7d335)). That fix is in the repo but was not deployed during the field week.

## 5. What the data refuses to say

| Question | Who we ask (code name) | Asked by, and by when |
|---|---|---|
| Did the message reach you, and did you open the link? If not, why not? | Customer-07, 08, 10 | GT, by Tue 15 Dec |
| You opened our message: what stopped you from booking again? | Customer-11 | TK, by Mon 14 Dec |
| When you booked on your lunch break, would you have used a link from the salon instead of messaging? | Customer-12 | AK, by Wed 16 Dec |

Every conversation is logged in `01-discovery/interview-logs/`, from log 13 on.

## 6. Claims

**Direction (two claims our counts support):**
1. A link sent as a message does not get used: of 4 people named, 0 booked, and the only outside booking happened with a teammate in the room.
2. The leave-by step is where bookings go wrong: 4 failed walks on it, and Customer-11's booking saved the wrong deadline at the same step.

**Not yet (one claim we are tempted to make, and who we must ask first):** "People don't need the finish time before booking." Nobody outside the team saw the product working this week, so we cannot say that. We ask Customer-11 and Customer-12 first.

## 7. What changes

**Comes off the plan:** sending the link as a bare WhatsApp message and waiting. 4 named, 1 sent for certain, 0 bookings.

**Goes on:** handing the link over in person or on a call, with a teammate there for the first open (Experiment 1). The one outside booking we have came this way. Also: every teammate opens the link once with `?team=1` before testing, because 9 team bookings in the field week were not filtered out.

## 8. Who is next

**Our field table as a funnel:** asked 4 · link delivered 1 confirmed · opened 0 known · did the first step 0 · reached the north star 0

| Next person (code name, role) | Channel, and our evidence for it | Sent by | Sent in the lab? |
|---|---|---|---|
| Customer-11, nail customer, friend of TK's mother | In person or on a call: she booked when TK was with her (log 11) | TK | No, after the lab |
| Customer-12, works full time, books on her lunch break | Phone call, as in her interview (log 12), then the link while still on the call | AK | No, after the lab |
| Customer-12's coworker, same work-schedule problem | Referral from log 12, Q10: interview first (log 13), link at the end of the call | AK | No, after the lab |
| Customer-07, agreed to be contacted again | Phone call from GT, who interviewed her (log 07) | GT | No, after the lab |

**The exact message we send before the call:** "Hi, it's Tekla, from the uni project we talked about on 23 November. Last time the booking page saved the wrong time when you picked when you had to leave; we fixed it. Can I call you for 5 minutes on Monday and stay on the line while you try it once?"

**Target before Lab 9:** 4 people holding a working link, each with a teammate on the call for the first open.
