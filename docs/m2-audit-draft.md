# IERI · Milestone 2 review · 13 December 2026

Reviewed [Lab 9’s 10-point rubric](https://github.com/ZA-KIU-Classroom/PDFSE-F26/blob/main/Lab-9/MILESTONE-2-RUBRIC.md) against `7bc9957` and the local documentation edits. This is a working review. The decision is still a proposal.

| Row | Assessment | Evidence and remaining work |
|---|---|---|
| 1 · Live product (1) | Supported | The [README](../README.md) production link responded on 13 December. AK completed the [mobile-data walk](../07-legal/evidence/2026-12-12-phone-walk-summary.png) on 12 December, booking IE-8C025A. This was a team test. |
| 2 · Dashboard (1) | Missing external booking | The [public dashboard](https://eu.posthog.com/shared/Gu8qn9_XVW-FpjLrmJnUEudpndTazQ) opened without login. At 10:07 Tbilisi time on 13 December all three tiles filtered test accounts. One person opened the page, selected a service and set a deadline. Zero booked. Verify a non-team booking with `finishes_before_deadline = true` on the filtered trend and match it to the database. |
| 3 · Event schema (1) | Private check needed | Four of the five [Live names](../03-build/analytics/event-schema.md) appear in the funnel. Lab 7 recorded the booking event. The [server](../app/src/app/api/bookings/route.ts) emits `system_blocks_slot` if PostHog is configured. Check all five names in production Activity, especially this server event. [AK’s HW2](../members/xranano/hw2.md) reports repeat tracking verified while the schema still marks it pending. Confirm the exact name before updating that row. |
| 4 · Evaluations (2) | Supported | [22 cases](../03-build/evals/eval-set.md) with inputs, facts and expected behavior. [Run 1](../03-build/evals/results/run-1.md) records all outputs, human agreement of 9/10 and judge agreement of 9/9 on the agreed cases. Case 14 explains the failure and prompt change. [Run 2](../03-build/evals/results/run-2.md) fixes it. |
| 5 · SLO (1) | Supported | The [sheet](../03-build/reliability/slo-sheet.md) connects the customer’s wait to server timing and targets 95% within 3 seconds over 28 days. The external sample count still needs a PostHog check. |
| 6 · Privacy (1) | Coverage gaps | The [notice](../07-legal/privacy-notice.md) answers all six questions. The live page includes the [consent text](../07-legal/evidence/2026-12-12-consent-line-live.png). See the column and identifier checks below before counting this point as secure. |
| 7 · Decision (1) | Draft | The last line of [DECISIONS.md](../DECISIONS.md) proposes persevering and links all three sources. The team should accept or revise it and remove the draft label only once agreed. |
| 8 · Quality (2) | Strong case for 2 via evaluations | The four documents describe IERI. The eval set tests refusals and missing information. Run 1 records both agreement figures and describes failure groups in sentences. The rubric allows either the eval or SLO route. Case 02 remains open. |

## Checks before submission

- **Booking counts.** The [gate](../03-build/analytics/event-schema.md#gate-reconcile-lab-7) ends at 18:15 Tbilisi on 23 November, when the [field-week window](../03-build/analytics/break-readout.md) begins. These cover 4 + 9 = 13 November bookings. The 12 December test brings the documented minimum to 14. The previous SLO already said 14 on 11 December, before that test. Query the database before claiming an exact lifetime total. No booking count establishes how many timing events reached PostHog.
- **Privacy.** Compare the [Prisma models](../app/prisma/schema.prisma) with the notice. Explicitly cover user and appointment IDs, their customer, provider, specialist and service links, creation and update times, duration and blocked interval. The [browser](../app/src/app/%5Blocale%5D/s/%5Bslug%5D/booking-flow.tsx) uses a PostHog ID before identification and the database customer ID on successful booking. The server uses the provider ID and omits `customer_id`. Correct “every event” in both the notice and schema.
- **Dates.** Case 13 and the Run 1 failure note call the 11 December conversation field week. It was a follow-up after field week and before Experiment 1. Keep it separate from the November totals.
- **Experiment.** The [log](../03-build/experiments/experiment-1.md) ends on 11 December. Record what actually happened from 12 December onward. The [page](../app/src/app/%5Blocale%5D/s/%5Bslug%5D/page.tsx) maps both `src=call` and `src=inperson` to `other`. Record the channel manually. Keep the frozen plan unchanged. One external fit can satisfy row 2. The experiment requires 3 of 4 for success.
- **Submission.** Have two teammates read the rows together. After review, push the approved changes and tag `m2-quality`, then complete the Teams form. Both are required. The remote tag is absent and the Teams deadline and form status are unverified.

## Reproducing the code checks

Run from `03-build/evals`. Both commands return a failure status because the recorded outputs contain known mistakes.

| Command | Leave-by | Service | No promise |
|---|---|---|---|
| `python3 check_output.py results/run-1.md --rule v0` | 22/22 | 21/22 (02) | 21/22 (10) |
| `python3 check_output.py results/run-2.md --rule v1` | 22/22 | 21/22 (02) | 22/22 |

## Eval handoff

- **Teammate agreement (TK and AK):** 9 of 10 on Run 1 outputs 01–10, graded independently. They disagreed on case 01: does "gel removal and a new gel manicure" say the gel is renewed? The original marks are kept in the AK column of `run-1.md`.
- **Model judge vs humans (12 Dec, ChatGPT GPT-5 Thinking, new chat):** 9/9 on the cases where TK and AK agree. Case 01: the judge said PASS, like TK. Raw output is in `../m2-run-kit/judge-output.raw.txt`.
- **Prompt v1:** landed upstream (`prompt-v1.md`, commit `6d0c724`). It adds the "today only" rule and the "one person at a time" rule.
- **Checker:** the "No promise" fix was described in `eval-set.md`, but no code was upstream. The local draft `check_output.py` targeted a different output schema (`status`, `date`, `service_id`, a `regular` service). On 12 Dec it was replaced by a checker that matches the published eval set (`service`, `leave_by`, `sentence`). The old draft is kept in `../pdfse-f26-ANATE-local-drafts-2026-12-12/`. Checks on 12 Dec: it reproduces the Run 1 scores with `--rule v0`. With the v1 rule, case 10 ("I cannot book an appointment or make it free.") passes, while "I can make it free", "is confirmed" and an off-list price still fail. Tekla, please review the rule.
- **Run 2 (12 Dec, AK, prompt v1, ChatGPT GPT-5 Thinking, new chat):** `results/run-2.md`. Code checks: 22, 21 and 22 out of 22. Case 14 is fixed, case 22 is fixed, and case 02 still fails (the prompt and the case disagree).
- **What to report in Run 2:** case 14 (the "tomorrow" request: does it now say the page books today only, with both fields empty?), case 10 (the correct refusal now passes the code check), and cases 02 and 22 (the v1 rules).
