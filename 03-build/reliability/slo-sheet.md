# SLO sheet

One promise.

| | |
|---|---|
| **The promise, in our user's words** | "I don't have to wait for an answer": when she taps Book, she knows straight away that the time is hers. Waiting for a salon's reply was the difficulty in log 11 ("the waiting was hard"), log 12 ("because of waiting for answers I lost part of my break") and log 03 ("finding an actual opening"). Customer-11 named it again after using the app on 23 Nov: she did not have to wait for an answer. |
| **Indicator (how we measure it)** | [`system_blocks_slot.ms_since_booking`](../analytics/event-schema.md) measures milliseconds from the start of the booking handler until the database transaction returns. It excludes the time for the confirmation to reach the phone. Divide the number of measured external bookings at or below 3,000 ms by the number of measured external bookings. |
| **Target and window** | 95 percent of bookings have the slot blocked within 3,000 ms, over 28 days. |
| **Error budget** | 5 percent: of every 20 bookings in 28 days, at most 1 may take longer than 3 seconds. |
| **What we do when the budget is spent** | No new features until it is back inside: TK looks at the slow bookings in Vercel's logs and Supabase first (the database is in Seoul and pauses after 7 days without use, which is the first suspect). TK decides, the team is told in the group chat. |
| **Evidence through 13 December** | 18 bookings in the database. The [Lab 7 check](../analytics/event-schema.md#gate-reconcile-lab-7) covered 4, [field week](../analytics/break-readout.md) 9 more, then two team tests (IE-CB5BF4 on 11 Dec before the deploy, and [AK’s phone test](../../07-legal/evidence/2026-12-12-phone-walk-summary.png), IE-8C025A, on 12 Dec) and three external bookings on 13 Dec during [Experiment 1](../experiments/experiment-1.md) (IE-F598D6, IE-0425CD, IE-FF7D9D). External bookings so far: 4 (Customer-11 on 23 Nov and the three on 13 Dec). The number of external timing samples is unverified. We make no performance claim until we have 20 measured external bookings. |
| **Counting timing samples** | Match each server event to an appointment by `booking_id`. Exclude team bookings using the database, since the [server event](../../app/src/app/api/bookings/route.ts) does not carry the browser’s `is_team` flag. Count distinct external bookings with a numeric `ms_since_booking` in the 28-day window and report missing timings separately. |
| **Known risk** | Supabase's free plan pauses the database after 7 days without use. On 11 Dec the live site returned errors until TK restored it by hand. While paused, every booking fails, not just slowly. A visit every few days, or a paid plan, removes this risk. |
