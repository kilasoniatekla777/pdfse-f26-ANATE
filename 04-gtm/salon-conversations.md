# Salon conversations

Talks with salons, the side that would pay. Salons by code name only.

## Salon-01

**When:** Tue 15 Dec 2026 · **Who talked:** TK, AK · **How:** in person, at a local nail salon

**The salon:** 10 artists. Takes bookings by phone and Instagram.

**What they said:**
- They get double bookings: two customers booked into the same time.
- The artists would like to see their own calendar.
- They sometimes lose a customer because they do not answer fast enough.
- They sometimes lose a customer because they do not show photos of each specialist's work.

**Interest:** they showed interest. No commitment asked for and none given.

**Price:** did not come up. They did not ask, and we did not say one.

**Matches what customers told us:** waiting for an answer (log 12, and the promise in our [SLO sheet](../03-build/reliability/slo-sheet.md)); no photos of work as a reason to drop a salon (log 11).

**What IERI already does:** a booked time is blocked at once (`system_blocks_slot`), so two customers cannot book the same time online.

**Not covered by IERI today:** photos of each specialist's work, and a calendar view per artist. The salon sees today's bookings on one page.

**Next:** first of the five salons in the pricing test.
