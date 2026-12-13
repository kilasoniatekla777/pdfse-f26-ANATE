# Privacy notice

Written with the `ieri.users` and `ieri.appointments` tables and `03-build/analytics/event-schema.md` open. IERI is a student project; the only salon on it is a test salon.

## What we hold

| What we hold | Why | Where it lives | Who can see it | How long |
|---|---|---|---|---|
| `users.name` (first name) | Identify the customer on the salon’s schedule | Our database (Supabase, Seoul region) | TK and anyone with the private salon link for today’s active bookings | Until the end of the course (January 2027), or earlier on request |
| `users.phone` | Contact the customer and recognise repeat bookings | Our database | TK and anyone with the private salon link for today’s active bookings | Same as the user record |
| `users.locale`, `users.role`, `users.status` | The page language and account type, set automatically | Our database | TK | Same as the `users` row |
| `users.email`, `users.phoneVerifiedAt`, `appointments.customerNote`, `appointments.providerNote` | Not used: these columns come from the IERI schema and stay empty | Our database | Nobody; they are empty | Removed if they are ever filled |
| `users.id`, `users.createdAt`, `users.updatedAt` | Link a customer to their bookings and record when the account was created or changed | Our database | TK | Same as the user record |
| `appointments.id`, `customerId`, `providerId`, `specialistId`, `serviceId` | Connect the booking to the customer, salon, specialist and service | Our database | TK | Until January 2027 or earlier on request |
| `appointments.reference`, `serviceNameSnapshot`, `startsAt`, `endsAt`, `customerDeadlineAt` | Identify the booking and show the service, appointment times and leave-by deadline | Our database | TK and anyone with the salon’s private link for today’s active bookings. The customer sees their own confirmation. | Same as the booking |
| `appointments.durationSnapshotMinutes`, `blockStartsAt`, `blockEndsAt` | Reserve the time needed for the service and prevent overlaps | Our database | TK | Same as the booking |
| `appointments.priceSnapshot`, `depositModeSnapshot`, `depositAmountSnapshot` | Preserve the price and deposit settings at booking time | Our database | TK | Same as the booking |
| `appointments.status`, `source`, `createdAt`, `updatedAt`, `cancelledAt`, `cancellationReason` | Record the booking channel, changes and any cancellation | Our database | TK | Same as the booking |
| `customer_id` on customer events | Connect visits to bookings. The browser uses its current PostHog identifier while browsing. After a successful booking it identifies the customer with `users.id` and sends that ID on booking and repeat events. | PostHog (EU) | Our team (TK, AK, GT) | PostHog’s default retention for our plan |
| `salon_id`, `service_id`, `source`, `includes_removal`, `duration_min`, `deadline_time`, `slots_shown`, `slots_fitting` | Understand how customers find a salon and which times fit | PostHog (EU) | Our team | Same as other analytics |
| `booking_id`, `service_id`, `duration_min`, `finishes_before_deadline`, `minutes_spare`, `days_since_last_booking` | Measure fitting appointments and repeat visits | PostHog (EU) | Our team | Same as other analytics |
| Server event `system_blocks_slot` with `salon_id`, `booking_id`, `slot_start`, `duration_min`, `ms_since_booking` | Measure how quickly a slot is reserved. The server identifies the salon by provider ID and omits the customer ID. | PostHog (EU) | Our team | Same as other analytics |
| `is_team` on browsers marked for testing | Exclude team activity from customer reports | PostHog (EU) | Our team | Same as other analytics |
| Page views and taps (PostHog's automatic capture: the page address, button text, rough location from the IP address, browser type) | To see which screen people stop on | PostHog (EU) | Our team | Same |
| Request logs (address requested, time, IP address) | Hosting needs them to run and debug the site | Vercel | TK, as the Vercel account owner | Vercel's default log retention |

The custom events in our [event schema](../03-build/analytics/event-schema.md) omit names, phone numbers and message text. Customer and booking IDs can be matched to database records by someone with access to both systems.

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
