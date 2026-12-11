# SLO sheet

One promise.

| | |
|---|---|
| **The promise, in our user's words** | "I don't have to wait for an answer": when she taps Book, she knows straight away that the time is hers. Waiting for a salon's reply was the difficulty in log 11 ("the waiting was hard"), log 12 ("because of waiting for answers I lost part of my break") and log 03 ("finding an actual opening"). Customer-11 named it again after using the app on 23 Nov: she did not have to wait for an answer. |
| **Indicator (how we measure it)** | `system_blocks_slot.ms_since_booking` from `03-build/analytics/event-schema.md`: milliseconds from the booking request reaching our server to the slot being written and blocked. Read in PostHog as a Trends insight on `system_blocks_slot`, property `ms_since_booking`, 95th percentile, internal filter on. |
| **Target and window** | 95 percent of bookings have the slot blocked within 3,000 ms, over 28 days. |
| **Error budget** | 5 percent: of every 20 bookings in 28 days, at most 1 may take longer than 3 seconds. |
| **What we do when the budget is spent** | No new features until it is back inside: TK looks at the slow bookings in Vercel's logs and Supabase first (the database is in Seoul and pauses after 7 days without use, which is the first suspect). TK decides, the team is told in the group chat. |
| **Today, with honest numbers** | 14 bookings ever, so at most 14 measurements, and only 1 of them from a real person (IE-3F9648, Customer-11). That is not enough to claim the target; we claim nothing until we have 20 bookings from real people. |
| **Known risk** | Supabase's free plan pauses the database after 7 days without use. On 11 Dec the live site returned errors until TK restored it by hand. While paused, every booking fails, not just slowly. A visit every few days, or a paid plan, removes this risk. |
