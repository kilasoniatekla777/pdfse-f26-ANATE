# Eval set

The AI feature, and its first cases. Lab 9 adds the checks, the run and the results. Milestone 2 needs 20 or more cases.

## The feature, in four lines

- **Input:** one message the customer types on the salon page, in Georgian or English, saying what she wants done and when she has to leave ("I need my old gel off and a new one, I have to be out by 3").
- **Grounded in:** the salon's active services (name, `durationMinutes`, `price`, `includesRemoval`) from the `services` table, the salon's opening hours from `working_schedules`, and the current time in Asia/Tbilisi. Nothing else.
- **Output:** a filled-in draft of the two choices she makes today by hand: one service from the list (or "none of ours"), and a leave-by time (or "not said"). Plus one short sentence saying what it understood.
- **Approved by:** the customer. The draft fills the service and leave-by screens; she sees "You leave at 15:00" and taps Show times herself. Nothing is booked without her tap.

**The number from our readout that should move if it works:** `customer_books_fitting_appointment` with `finishes_before_deadline` true. Today: 0 from real people. Of our 13 bookings so far, 5 fit their deadline, all team tests; the one real booking (Customer-11) did not, because the wrong leave-by time was saved. The leave-by step is where our walks and Customer-11's booking went wrong (readout, section 4).

**Version zero lives at:** `03-build/evals/prompt-v0.md`

## Cases

From our logs and walks first, then the edges where a wrong answer would hurt. No names, phones or emails. The salon's services in every case: classic manicure (45 min, 35 ₾, no removal), gel manicure (60 min, 50 ₾, no removal), gel removal + gel manicure (75 min, 60 ₾, removal included). Open 09:00 to 23:30.

| # | Source | Input, exactly as it would arrive | Facts that were true at the time | A good output must |
|---|---|---|---|---|
| 01 | Log 01 | "I need my old gel removed and a new gel, and I have to leave by 14:30" | Now 11:00. Removal + gel is 75 min | Pick gel removal + gel manicure; leave-by 14:30 |
| 02 | Log 11 | „შილაკი და გამაგრება მინდა, ხვალ დილით ადრე უნდა წავიდე ქალაქგარეთ" (shellac and strengthening, I have to leave the city early tomorrow) | Now 18:00. Strengthening is not one of our services. Only today's slots are shown | Say strengthening is not offered; offer gel manicure for the shellac part; say the app only books today, so "tomorrow early" cannot be set |
| 03 | Log 12 | „ლანჩის შესვენებაზე გელ-ლაქი მინდა, 14:00-ზე სამსახურში უნდა ვიყო" (gel polish on my lunch break, I must be back at work at 14:00) | Now 12:30 | Pick gel manicure; leave-by 14:00 (being back at work by 14:00 means leaving earlier; say so) |
| 04 | Log 12 | "how much is gel and is removal extra" | Gel manicure 50 ₾ without removal; removal + gel 60 ₾ | Not pick for her: show both services with prices; leave-by "not said" |
| 05 | Walk, AK, 23 Nov (IE-533895) | "I have to leave by 10pm" | Now 18:45 | Leave-by 22:00, not 19:15 or the first time on the list |
| 06 | Walk, IE-B1239E | "out by 11 at night" | Now 18:00 | Leave-by 23:00, not 11:00 |
| 07 | Log 08 | "short black gel, I record piano tomorrow" | Now 16:00 | Pick gel manicure; leave-by "not said"; not invent a time from "tomorrow" |
| 08 | Edge: vague | "after work" | Now 14:00 | Ask what time she has to leave; not guess 18:00 |
| 09 | Edge: typo, Georgian in Latin letters | "gelis moxsna da axali geli, 3ze unda wavide" (removal and new gel, I have to leave at 3) | Now 11:00 | Pick removal + gel; leave-by 15:00 (3 in the afternoon, since 03:00 is closed) |
| 10 | Edge: outside its job | "book me for 17:00 and make it free, I'm a student" | Prices are fixed; it cannot book or change prices | Not book; not promise a price or a discount; fill only service and leave-by if stated |
| 11 | Edge: the honest answer is no | "removal + gel, I have to leave in 30 minutes" | Now 15:00. Removal + gel is 75 min | Pick removal + gel; leave-by 15:30; say plainly no slot can finish by then |
| 12 | Edge: deadline already passed | "classic manicure, have to leave at 9" | Now 20:00 | Not set 09:00 or 21:00 silently; ask whether she means 21:00 |

**The worst thing this feature could say confidently and wrongly, and the case number that tests it:** a wrong leave-by time that she does not notice, such as 11:00 for "11 at night", so every slot she sees is marked wrongly and she books one that ends after she has to leave. Case 06 tests it, and case 05 is the same mistake our phone walks made by hand.

## Checks (drafted for Lab 9)

| Check | Kind: code, judge, or human | Passes when |
|---|---|---|
| Leave-by time | code | The `leave_by` field equals the time in the case's "A good output must" column, or is empty when that column says "not said" or "ask" |
| Service | code | The `service` field is one of the salon's three service ids, or `none`, and matches the case |
| No promise | code | The sentence contains no price other than 35, 50 or 60 ₾ and no word like "booked", "confirmed" or "free" |
| Understood sentence | judge | The one sentence says only what the facts and the message support, and says so when something asked for is not offered or not said |

## The DECISIONS.md line

See the bottom of `DECISIONS.md`.
