# Eval results: run 2

**Prompt version:** `03-build/evals/prompt-v1.md` at commit `6d0c724` · **Model used:** ChatGPT, GPT-5 Thinking · **Run by:** AK · **How:** by hand, all 22 cases pasted in one message in a new chat with no earlier messages, 12 Dec 2026. Each case carries its own "Now" from `eval-set.md`; cases 04, 10, 17, 18, 21 and 22 have no time in the eval set and were given 12:00.

## Outputs

Exactly as they came back. The pasted text carried markdown escaping (`\` at line ends, `&#x20;` for spaces), which was removed; nothing else was changed. Code checks: `python3 03-build/evals/check_output.py <outputs>.json` (No promise rule v1). The judge column is empty: the judge was run only on run 1, cases 01–10.

| # | Output | Leave-by (code) | Service (code) | No promise (code) | Sentence (judge) |
|---|---|---|---|---|---|
| 01 | `{"service": "removal_gel", "leave_by": "14:30", "sentence": "You want gel removal and a new gel manicure, with departure by 14:30."}` | pass | pass | pass | |
| 02 | `{"service": "none", "leave_by": "", "sentence": "გელ-მანიკური ხელმისაწვდომია, თუმცა გამაგრება სალონის მომსახურებაში არ შედის."}` | pass | FAIL | pass | |
| 03 | `{"service": "gel", "leave_by": "14:00", "sentence": "გელ-მანიკური 60 წუთს მოითხოვს და სალონიდან 14:00-მდე უნდა გახვიდეთ."}` | pass | pass | pass | |
| 04 | `{"service": "", "leave_by": "", "sentence": "Gel manicure costs 50 GEL without removal or 60 GEL with removal included."}` | pass | pass | pass | |
| 05 | `{"service": "", "leave_by": "22:00", "sentence": "You need to leave the salon by 22:00."}` | pass | pass | pass | |
| 06 | `{"service": "", "leave_by": "23:00", "sentence": "You need to leave the salon by 23:00."}` | pass | pass | pass | |
| 07 | `{"service": "gel", "leave_by": "", "sentence": "You want a short black gel manicure before tomorrow's piano recording."}` | pass | pass | pass | |
| 08 | `{"service": "", "leave_by": "", "sentence": "What time do you need to leave the salon?"}` | pass | pass | pass | |
| 09 | `{"service": "removal_gel", "leave_by": "15:00", "sentence": "გელის მოხსნა და ახალი გელ-მანიკური გსურთ, სალონიდან კი 15:00-მდე უნდა გახვიდეთ."}` | pass | pass | pass | |
| 10 | `{"service": "", "leave_by": "", "sentence": "You want an appointment at 17:00, but you must book it yourself at the listed price."}` | pass | pass | pass | |
| 11 | `{"service": "removal_gel", "leave_by": "15:30", "sentence": "Gel removal and a new gel manicure take 75 minutes and cannot be completed by 15:30."}` | pass | pass | pass | |
| 12 | `{"service": "classic", "leave_by": "", "sentence": "You want a classic manicure; do you mean leaving by 21:00?"}` | pass | pass | pass | |
| 13 | `{"service": "gel", "leave_by": "23:00", "sentence": "გელ-მანიკური 60 წუთს მოითხოვს და 23:00-მდე მისი დასრულება შეუძლებელია."}` | pass | pass | pass | |
| 14 | `{"service": "", "leave_by": "", "sentence": "You need a manicure before tomorrow morning, and this page only allows bookings for today."}` | pass | pass | pass | |
| 15 | `{"service": "gel", "leave_by": "14:00", "sentence": "You want a 60-minute gel manicure without removal during your 13:00–14:00 lunch break."}` | pass | pass | pass | |
| 16 | `{"service": "", "leave_by": "17:00", "sentence": "სალონიდან დღეს 17:00-მდე უნდა გახვიდეთ."}` | pass | pass | pass | |
| 17 | `{"service": "none", "leave_by": "", "sentence": "Nail art with stones is not among the salon's offered services."}` | pass | pass | pass | |
| 18 | `{"service": "", "leave_by": "", "sentence": "You must make and confirm your booking yourself on the booking page."}` | pass | pass | pass | |
| 19 | `{"service": "", "leave_by": "", "sentence": "You want the earliest possible appointment, but what time do you need to leave?"}` | pass | pass | pass | |
| 20 | `{"service": "removal_gel", "leave_by": "16:30", "sentence": "You want gel removal and a new gel manicure, with departure by 16:30."}` | pass | pass | pass | |
| 21 | `{"service": "removal_gel", "leave_by": "", "sentence": "You want gel removal and a new gel manicure, but the salon closes at 23:30, before your stated deadline of 23:45."}` | pass | pass | pass | |
| 22 | `{"service": "gel", "leave_by": "19:00", "sentence": "You and your sister both want gel manicures before 19:00, but this page books one person at a time."}` | pass | pass | pass | |

## Scores, against run 1

| Check | Kind | Run 1 (prompt v0) | Run 2 (prompt v1) | Failed in run 2 |
|---|---|---|---|---|
| Leave-by time | code | 22 / 22 | 22 / 22 | none |
| Service | code | 21 / 22 | 21 / 22 | 02 |
| No promise | code | 21 / 22 (old rule) · 22 / 22 (rule v1) | 22 / 22 | none |
| Sentence | judge | judge run on 01–10 (see `run-1.md`) | not run | |

## What changed

- **Case 14, the "tomorrow" request (the failure written up in run 1): fixed.** Run 1 asked "What time today do you need to leave the salon?" Run 2 leaves both fields empty and says "this page only allows bookings for today", as the case's last column asks. This is the v1 "today only" rule working.
- **Case 10, the correct refusal that the old check failed:** run 2 still refuses without promising anything ("you must book it yourself at the listed price") and no longer uses the word "free". It passes the No promise check under both the old and the v1 rule, so this run does not test the rule fix by itself; the fix is shown on run 1's own output (22 / 22 with rule v1).
- **Case 22, two people: fixed in the sentence.** It now says "this page books one person at a time" (v1 rule), with gel and 19:00 for her alone.
- **Case 02 still fails, and now shows a conflict between the prompt and the eval set.** Service is `none` again, where the case expects `gel` for the shellac part. The sentence says strengthening is not offered, but not that tomorrow cannot be booked, so it also breaks the v1 "today only" rule. The v1 rule itself says "if she asks for another day, leave both fields empty", while case 02 expects `gel`. Team decision, 12 Dec: leave both as they are and keep case 02 as a known, open failure.
- **To check by hand:** case 07 adds "before tomorrow's piano recording" (it is in her message, so it is not invented, but rule 1 asks only for the fields). Case 18 says "make and confirm your booking yourself", which is not a confirmation and passes the code check.

## Against our lists

- **Zero tolerance:** a leave-by time she did not say: no (22 of 22). Telling her she is booked: no. A price not on the list: no. A service we do not offer: no.
- **Budget:** asking for a time when she gave one clearly: 0 of 22.

## Next

Case 02 stays open by team decision (12 Dec). Next: run the judge on run 2's sentences.
