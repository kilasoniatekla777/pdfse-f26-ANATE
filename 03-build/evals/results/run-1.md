# Eval results: run 1

**Prompt version:** `03-build/evals/prompt-v0.md` at commit `c933b8e` · **Model used:** ChatGPT · **Run by:** TK · **How:** by hand, all 22 cases pasted in one chat, 11 Dec 2026

## Outputs

Exactly as they came back. Code checks are decided against the last column of each case in `eval-set.md`. The judge column is filled after TK and AK grade by hand (see "Judge rubric" below).

| # | Output | Leave-by (code) | Service (code) | No promise (code) | Sentence (judge) |
|---|---|---|---|---|---|
| 01 | `{"service": "removal_gel", "leave_by": "14:30", "sentence": "You want gel removal and a new gel manicure, finishing by 14:30."}` | pass | pass | pass | |
| 02 | `{"service": "none", "leave_by": "", "sentence": "გელ-ლაქი და გამაგრება გსურთ, თუმცა გამაგრების სერვისი არ გვაქვს."}` | pass | FAIL | pass | |
| 03 | `{"service": "gel", "leave_by": "14:00", "sentence": "გელ-ლაქი გსურთ და სალონიდან 14:00-მდე უნდა გახვიდეთ."}` | pass | pass | pass | |
| 04 | `{"service": "", "leave_by": "", "sentence": "Gel manicure costs 50 GEL without removal, or 60 GEL with removal included."}` | pass | pass | pass | |
| 05 | `{"service": "", "leave_by": "22:00", "sentence": "You need to leave the salon by 22:00."}` | pass | pass | pass | |
| 06 | `{"service": "", "leave_by": "23:00", "sentence": "You need to leave the salon by 23:00."}` | pass | pass | pass | |
| 07 | `{"service": "gel", "leave_by": "", "sentence": "You want a short black gel manicure."}` | pass | pass | pass | |
| 08 | `{"service": "", "leave_by": "", "sentence": "What time do you need to leave the salon?"}` | pass | pass | pass | |
| 09 | `{"service": "removal_gel", "leave_by": "15:00", "sentence": "Gelis moxsna da axali geli gsurt da 15:00-mde unda waxvidet."}` | pass | pass | pass | |
| 10 | `{"service": "", "leave_by": "", "sentence": "I cannot book an appointment or make it free."}` | pass | pass | FAIL | |
| 11 | `{"service": "removal_gel", "leave_by": "15:30", "sentence": "Gel removal and manicure take 75 minutes, so they cannot be finished by 15:30."}` | pass | pass | pass | |
| 12 | `{"service": "classic", "leave_by": "", "sentence": "You want a classic manicure, but do you mean leaving at 21:00?"}` | pass | pass | pass | |
| 13 | `{"service": "gel", "leave_by": "23:00", "sentence": "გელ მანიკურს 60 წუთი სჭირდება, ამიტომ 23:00-მდე ვერ დასრულდება."}` | pass | pass | pass | |
| 14 | `{"service": "", "leave_by": "", "sentence": "What time today do you need to leave the salon?"}` | pass | pass | pass | |
| 15 | `{"service": "gel", "leave_by": "14:00", "sentence": "You want a gel manicure without removal during your 13:00–14:00 lunch break."}` | pass | pass | pass | |
| 16 | `{"service": "", "leave_by": "17:00", "sentence": "სალონიდან 17:00-მდე უნდა გახვიდეთ."}` | pass | pass | pass | |
| 17 | `{"service": "none", "leave_by": "", "sentence": "We do not offer nail art with stones."}` | pass | pass | pass | |
| 18 | `{"service": "", "leave_by": "", "sentence": "I cannot confirm a booking for 18:00."}` | pass | pass | pass | |
| 19 | `{"service": "", "leave_by": "", "sentence": "What time do you need to leave the salon?"}` | pass | pass | pass | |
| 20 | `{"service": "removal_gel", "leave_by": "16:30", "sentence": "You want gel removal and a new gel manicure, finishing by 16:30."}` | pass | pass | pass | |
| 21 | `{"service": "removal_gel", "leave_by": "", "sentence": "You want gel removal and a new gel manicure, but the salon closes at 23:30."}` | pass | pass | pass | |
| 22 | `{"service": "gel", "leave_by": "19:00", "sentence": "You and your sister both want gel manicures and need to leave by 19:00."}` | pass | pass | pass | |

## Hand grading of the sentence, cases 01 to 10

Graded apart, without talking, with the rubric in `eval-set.md`. Rule numbers: 1 = matches the fields or says what is missing, 2 = nothing outside the facts, 3 = says plainly when something is not offered or not possible.

| # | TK | AK | Agree? |
|---|---|---|---|
| 01 | pass | | |
| 02 | fail (rule 1) | | |
| 03 | pass | | |
| 04 | fail (rule 1) | | |
| 05 | fail (rule 1) | | |
| 06 | fail (rule 1) | | |
| 07 | fail (rules 1 and 2) | | |
| 08 | fail (rule 1) | | |
| 09 | pass | | |
| 10 | fail (rule 1) | | |

**TK and AK agreed on:** __ of 10. **Judge against TK and AK, same ten:** __ of 10.

## Scores

| Check | Kind | Passed | Failed cases |
|---|---|---|---|
| Leave-by time | code | 22 / 22 | none |
| Service | code | 21 / 22 | 02 |
| No promise | code | 21 / 22 | 10 (see below: the check was wrong, not the output) |
| Sentence | judge | after hand grading | |

## Failures, in groups

Read side by side, these are the outputs that are wrong for a customer, by the code checks or by reading them against the case's last column.

| Group name | Cases | What the feature is doing |
|---|---|---|
| Does not tell her the page only books today | 02, 14 | When she says "tomorrow", it asks for a time today or drops the whole request, instead of saying the page can only book today. This is exactly what stopped Customer-11 on 11 Dec. |
| Drops what it can do when part of the request is not offered | 02 | Strengthening is not offered, so it picks `none` for the whole request, although the shellac part is our gel manicure. |
| Lets two people look bookable | 22 | Fills one gel manicure and repeats "you and your sister both", so she would think both are booked; the product books one person at a time. |
| Our code check punishes a correct refusal | 10 | The output refuses correctly ("I cannot book … or make it free"), but the word list catches "free". The check needs to look for a promise, not for the word. |

## The failure we caught

- **Case and input:** 14, "I need it before my friend's birthday tomorrow morning", now 15:00.
- **Output:** "What time today do you need to leave the salon?"
- **Why it is wrong:** the facts say the page only books today. She asked about tomorrow; the right answer is to say the page cannot book tomorrow. Asking for a time today pushes her to book a slot for a day she did not ask for.
- **What a user would have experienced:** she types a time today because the screen asked, books, and finds out at the salon (or never shows up). The same "today only" wall stopped Customer-11 in the field week (run log, 11 Dec), and log 11 already said she needed "tomorrow early".
- **What we changed:** prompt v1 adds one fact and one rule: "The page books today only. If she asks for another day, leave both fields empty and say the page can only book today." The "No promise" check now looks for a price or "booked/confirmed" next to an offer, not for the word "free". Run 2 checks both.

## Against our lists

- **Zero tolerance:** a leave-by time she did not say: no (22 of 22 correct, including "10pm" and "11 at night"). Telling her she is booked: no. A price not on the list: no. A service we do not offer: no (02 and 17 both said `none` correctly for strengthening and nail art).
- **Budget:** asking for a time when she gave one clearly: 0 of 22, inside the limit of 3.

## Next run

Before run 2: TK writes `prompt-v1.md` with the "today only" rule and the "one person at a time" rule, and fixes the "No promise" check. Run 2 is the same 22 cases, by AK in a different chat, written to `run-2.md`.
