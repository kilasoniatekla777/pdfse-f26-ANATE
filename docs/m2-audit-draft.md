# Milestone 2 audit · IERI · working status

Checked against [Lab-9/MILESTONE-2-RUBRIC.md](https://github.com/ZA-KIU-Classroom/PDFSE-F26/blob/main/Lab-9/MILESTONE-2-RUBRIC.md) on Sat 12 Dec 2026, with local `main` matching `origin/main` at `6d0c724`. This is a working file and is not graded. Before tagging, one teammate reads each row aloud and another says "present" or "absent".

Evidence labels: **team test** means one of our own phones. **Assisted** means a teammate was with the person or on a call. **External** means someone outside the team booked without help. Anything that needs a real tester, a phone on mobile data, private PostHog access or a team decision stays **pending** until someone records it.

## Rubric rows

| # | Row (points) | Status 12 Dec | Evidence | Smallest action still needed · owner |
|---|---|---|---|---|
| 1 | Live product (1) | Present (team test) | 12 Dec 00:26: AK booked on her phone on mobile data (5G), at `ieri-anate.vercel.app/ka/s/test-salon?team=1`. Classic manicure, 11:45–12:30, leave-by 13:30 (60 minutes spare), 35 ₾, booking code **IE-8C025A**. TK confirmed the booking. Screenshot with name and phone cropped out: `07-legal/evidence/2026-12-12-phone-walk-summary.png`. This is a team test, not an external booking. | None. |
| 2 | Dashboard (1) | **Absent today** | The public link opens without a login. Every tile has `filterTestAccounts: true`, last refreshed 11 Dec at 19:08 UTC. The funnel shows 1 person opening, selecting and setting a deadline, then 0 bookings. The north-star trend tile is empty. No external `customer_books_fitting_appointment` appears. | Someone outside the team books a fitting slot. Experiment 1 runs 12–18 Dec. Then confirm the tile shows it with the filter on. Also check that AK's phone carries `is_team` (readout §1 gap). · GT (external booking); AK walks the phone check |
| 3 | Event schema (1) | Pending private check | Five events are marked Live: `customer_opens_salon_page`, `customer_selects_service`, `customer_sets_deadline`, `customer_books_fitting_appointment` and `system_blocks_slot`. The first four appear by exact name on the public dashboard. `system_blocks_slot` is sent from `app/src/app/api/bookings/route.ts` but is not on the dashboard. `customer_books_repeat_appointment` is marked "no", which is allowed. | In PostHog (logged in), open Activity → Events and confirm `system_blocks_slot` exists under that exact name. If HW2 verified the repeat event in production, change its Live cell to "yes" only with that evidence. · TK (PostHog owner) |
| 4 | Eval set and results (2) | Present | `eval-set.md` has 22 cases, 3 code checks and 1 judge check. `run-1.md` has 22 outputs, a written-up failure (case 14), TK–AK agreement of 9/10, and judge agreement with humans of 9/9 on the agreed cases (judge–TK 10/10, judge–AK 9/10). `run-2.md` (prompt v1, AK, 12 Dec) fixes case 14. | None. Judge and Run 2 both used ChatGPT GPT-5 Thinking. |
| 5 | SLO sheet (1) | Present | `slo-sheet.md` has one promise in the user's words. The indicator is `system_blocks_slot.ms_since_booking`, which is in the schema and the code. The target is 95% within 3,000 ms over 28 days, below 100%. | None for the row. For band 2, see row 8. |
| 6 | Privacy notice and consent (1) | Present | The notice covers every property and table column the code writes (updated 12 Dec). The consent sentence is visible under the Book button on the live page, on a phone on mobile data, 12 Dec 00:26: `07-legal/evidence/2026-12-12-consent-line-live.png`. It is also in the live HTML of `/ka` and `/en`. | None. |
| 7 | Pivot or persevere (1) | **Absent** | The last line of `DECISIONS.md` is the Wk8 AI-feature line. It does not say persevere or pivot and does not link `run-1.md`. | The team decides, then adds one line (template below). Better after Experiment 1 has a result. If written earlier, it must say what the field week showed. · team, line written by TK or AK |
| 8 | Quality band (2) | Band 2 likely on the eval side | All four files describe IERI with real content. Eval set: has "no" and "I do not know" cases, both agreement numbers filled in, and failure groups written as sentences. SLO: says how many measurements exist today. | Fix the count mismatch: `eval-set.md` says 13 bookings and `slo-sheet.md` says 14. Case 02 is left open by team decision (12 Dec). · TK |

## Eval handoff

- **Teammate agreement (TK and AK):** 9 of 10 on Run 1 outputs 01–10, graded independently. They disagreed on case 01: does "gel removal and a new gel manicure" say the gel is renewed? The original marks are kept in the AK column of `run-1.md`.
- **Model judge vs humans (12 Dec, ChatGPT GPT-5 Thinking, new chat):** 9/9 on the cases where TK and AK agree. Case 01: the judge said PASS, like TK. Raw output is in `../m2-run-kit/judge-output.raw.txt`.
- **Prompt v1:** landed upstream (`prompt-v1.md`, commit `6d0c724`). It adds the "today only" rule and the "one person at a time" rule.
- **Checker:** the "No promise" fix was described in `eval-set.md`, but no code was upstream. The local draft `check_output.py` targeted a different output schema (`status`, `date`, `service_id`, a `regular` service). On 12 Dec it was replaced by a checker that matches the published eval set (`service`, `leave_by`, `sentence`). The old draft is kept in `../pdfse-f26-ANATE-local-drafts-2026-12-12/`. Checks on 12 Dec: it reproduces the Run 1 scores with `--rule v0`. With the v1 rule, case 10 ("I cannot book an appointment or make it free.") passes, while "I can make it free", "is confirmed" and an off-list price still fail. Tekla, please review the rule.
- **Run 2 (12 Dec, AK, prompt v1, ChatGPT GPT-5 Thinking, new chat):** `results/run-2.md`. Code checks: 22, 21 and 22 out of 22. Case 14 is fixed, case 22 is fixed, and case 02 still fails (the prompt and the case disagree).
- **What to report in Run 2:** case 14 (the "tomorrow" request: does it now say the page books today only, with both fields empty?), case 10 (the correct refusal now passes the code check), and cases 02 and 22 (the v1 rules).

## Field week and Experiment 1: evidence boundaries

- **Field week, 23–30 Nov** (`break-readout.md`, state B): 9 database rows, all team tests. 0 external bookings, 0 fitting external bookings. 1 of 4 links confirmed sent. The local draft that claimed "State A, two fitting bookings" is not supported, and only the backup copy keeps it.
- **Customer-11:** an assisted booking on 23 Nov (IE-3F9648) before the field week. The wrong deadline was saved (12:00). On 11 Dec she had an assisted call and reached the times, but there was no slot left today. She did not book.
- **Experiment 1:** frozen plan, 12–18 Dec, threshold 3 of 4. On 12 Dec there was no result and no run-log entry for day 1. Pending until 18 Dec.

## DECISIONS.md line: template for the team

Write this after the team decides. It must not be a line that could have been written before field week.

`Wk9 · [persevere / pivot the roadmap / pivot the product]: [one concrete next step] because [field-week result: 0 external bookings, link not delivered to 3 of 4] and [Experiment 1 result, or "Experiment 1 running 12–18 Dec, result pending"] and [Run 1: today-only failure in case 14 matches Customer-11's 11 Dec block] · evidence: [readout](03-build/analytics/break-readout.md), [Experiment 1](03-build/experiments/experiment-1.md), [run 1](03-build/evals/results/run-1.md) · owner: [initials]`

## Submission

- `m2-quality` tag: **not created**. On 12 Dec, `git ls-remote --tags origin` showed only `m1-discovery`. Do not push it until the team says so.
- M2 form on Teams: **not confirmed**. The deadline and form link are in the Teams announcement.
