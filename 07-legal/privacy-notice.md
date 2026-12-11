# Privacy notice

Written with the `ieri.users` and `ieri.appointments` tables and `03-build/analytics/event-schema.md` open. IERI is a student project; the only salon on it is a test salon.

## What we hold

| What we hold | Why | Where it lives | Who can see it | How long |
|---|---|---|---|---|
| `users.name` (first name) | So the salon knows whose booking it is | Our database (Supabase, Seoul region) | The salon, on its private bookings page; TK, as the database owner | Until the end of the course (January 2027), or earlier on request |
| `users.phone` | So the salon can reach her about the booking; also how we recognise a returning customer | Our database | The salon's private page; TK | Same |
| `users.locale`, `users.role`, `users.status` | The page language and account type, set automatically | Our database | TK | Same as the `users` row |
| `users.email`, `users.phoneVerifiedAt`, `appointments.customerNote`, `appointments.providerNote` | Not used: these columns come from the IERI schema and stay empty | Our database | Nobody; they are empty | Removed if they are ever filled |
| `appointments`: service, price, start, end, `customerDeadlineAt`, `status`, `reference`, `source`, the deposit settings copied from the service, and cancellation time and reason if the booking is cancelled | To hold the slot, show the salon the booking, and check that it ends before she has to leave | Our database | The salon's private page (service, start, finish, leave-by time); TK | Same |
| `customer_id` on every event (an id our app makes up) | To count visits and bookings per person without knowing who she is | PostHog (EU) | Our team (TK, AK, GT) | PostHog's default retention for our plan |
| `salon_id`, `booking_id`, `deadline_time`, `service_id`, `duration_min`, `includes_removal`, `finishes_before_deadline`, `minutes_spare`, `slots_shown`, `slots_fitting`, `source`, `slot_start`, `ms_since_booking`, `days_since_last_booking`, and `is_team` (set only on our own phones) | To see where people stop and whether bookings fit their plan | PostHog (EU) | Our team | Same |
| Page views and taps (PostHog's automatic capture: the page address, button text, rough location from the IP address, browser type) | To see which screen people stop on | PostHog (EU) | Our team | Same |
| Request logs (address requested, time, IP address) | Hosting needs them to run and debug the site | Vercel | TK, as the Vercel account owner | Vercel's default log retention |

No name, phone number or message text is ever sent to PostHog.

**What our AI feature sends out of our product:** nothing yet; it is not built. When it is, it will send only the customer's typed message, the salon's three services and opening hours, and the current time to the model provider. It will not send her name or phone, and we will tell her on the page before she types.

**How to ask us to delete your data:** write to Tekla Kilasonia at kilasonia.tekla@kiu.edu.ge with the booking code (IE-…). We delete the `users` row and its bookings within 7 days and reply when it is done.

## The consent line

The exact sentence on our page, and where it appears: under the "Book this appointment" button, on the step where she types her first name and phone:

- English page: "IERI is a student project. We count visits and bookings to see if it works. Your first name and phone are kept only to hold this booking, and only the salon and our team can see them."
- Georgian page: „IERI სტუდენტური პროექტია. ვითვლით ვიზიტებს და ჯავშნებს, რომ გავიგოთ მუშაობს თუ არა. თქვენს სახელს და ტელეფონს ვინახავთ მხოლოდ ამ ჯავშნისთვის და მათ ხედავს მხოლოდ სალონი და ჩვენი გუნდი."

Live at https://ieri-anate.vercel.app/ka/s/test-salon (choose a service, a leave-by time and a slot to reach that step). Live since 11 Dec 2026.

## What we checked

Six questions, asked of our two busiest flows: **the customer booking** (salon page to "booked") and **the salon's private bookings page**.

| Question | What could happen | Why it is possible today | What we did, or "known gap" |
|---|---|---|---|
| Who could pretend to be someone else? | Someone books with another person's name and phone | We do not check the phone number (no SMS code) | Known gap. IERI's SMS login is on the cut list; the salon sees the booking and can call the number to check |
| What could be changed that should not be? | A booking is changed or a slot is double-booked | Only our server writes to the database; the booking route refuses overlaps inside a database transaction and, since 1b7d335, any slot that ends after the leave-by time | Checked on the live site on 11 Dec: a late slot was refused with `deadline_exceeded` |
| What could someone do and then deny? | Book and later say it was not them | No sign-in, so a booking is tied only to a name and phone | Known gap. We keep the booking code and the time it was made; for a student test salon we accept this |
| What could the wrong person see? | Someone sees customers' names and phones | The salon's private page shows them to anyone who has its link; the token in the link is long and random, but a forwarded link works for anyone | Known gap. The link is given in person only (Sprint 2, S5b) and never put in the repo or a group chat; if it leaks, TK changes `SALON_ADMIN_TOKEN` in Vercel and redeploys |
| What could be made unavailable? | The page stops working, or all slots are filled with fake bookings | Supabase's free plan pauses after 7 days without use (it did, until TK restored it on 11 Dec); there is no limit on how many bookings one person can make | Known gap. See the SLO sheet's known risk; a limit per phone number is a candidate for Sprint 3 |
| Who could do more than they are meant to? | Someone with the salon link sees every booking, not only their own | The salon page has one shared token, no separate roles | Known gap, accepted while there is one test salon run by our team |
