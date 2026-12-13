# Homework 2 · Guja Tsitaishvili (@guja-tsitaishvili) · ANATE

## 1. Ship report

| What I shipped | Story or rung | Commit link(s), from my account | Live at the production URL? | Walked or checked by |
|---|---|---|---|---|
| Interview log 09: backgammon player, found that explaining the nail shape was the difficulty, not the slot | Discovery | [477cb17](https://github.com/kilasoniatekla777/pdfse-f26-ANATE/commit/477cb174d8670509ec1bb8b2757f0d401539d76a) | n/a | Myself (committed directly to main) |
| Interview log 10: pianist, same finding (explaining the spec by phone/app note), plus the Q7 Mom Test slip | Discovery | [d7b11d7](https://github.com/kilasoniatekla777/pdfse-f26-ANATE/commit/d7b11d735eaf93b5c036fa884fc8caa897604c05) | n/a | Myself (committed directly to main) |

**The piece I am least sure works for a real person, and how I will know:** The leave-by time selector. Customer-11's deadline saved incorrectly in a previous test, and I want to verify if the current fix handles edge cases reliably before a real user depends on it. I will know by checking the `ieri.appointments` database after the next live booking to ensure the saved time matches the user's input.

**One thing I did that was not my assigned story:** Nothing. I focused strictly on my assigned discovery tasks and logging interviews 09 and 10.

## 2. Pattern journal, Weeks 5 to 7

*Note: I did not write these entries in their own weeks. They are written on December 13, 2026, based on my interview logs and the repository.*

### Week 5 · One metric that matters
In interviews 09 and 10, both customers revealed that the hardest part was explaining the nail finish (shape, thickness) to the technician, not finding a slot. I logged this friction clearly. While the north star remains booking before the deadline, this finding highlights that a successful booking also depends on the technician understanding the request, which is a communication risk we need to monitor.

### Week 6 · The smallest complete journey
During week 6, I reviewed the MVP boundary against our findings from logs 07 and 08. I did not argue for changes or cut features, as the MVP boundary was already defined and owned by Tekla. My contribution was ensuring my interview logs aligned with the existing scope and did not introduce scope creep.

### Week 7 · Ship to learn
The messages to Customers 07, 08, and 10 on Nov 26 were not confirmed as sent because I was waiting for the final testing link to be ready and lost track of the date. I learned that I must set explicit calendar reminders for outreach deadlines and communicate delays to the team immediately, rather than waiting for perfect conditions.

## 3. My DECISIONS.md lines

I own no DECISIONS lines. However, my work on Interview logs 09 and 10 is documented in the repository and serves as available evidence for the team's ongoing synthesis (as noted in the Wk5 DECISIONS.md line: "Interviews: 8 real logs; 09 … and 10 … are being recruited…").

## 4. My person this week

**The field-week person I am responsible for:** Customer-07, booked a nail repair and a fresh set at short notice (log 07; agreed to be contacted again).  
**How and when the link reaches them:** The call has not happened yet. My plan is to call Customer-07 on [Monday, 14 Dec] before 18:00, share the link ending in `?src=call`, and stay on the line to observe their first interaction without tapping anything for them.
