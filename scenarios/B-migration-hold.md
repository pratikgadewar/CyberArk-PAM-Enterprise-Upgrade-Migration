# Scenario B — Fictional migration held before cutover

**Scenario:** A hypothetical self-hosted migration to a replacement environment has no completed compatibility review, a failed recovery rehearsal and an unavailable application owner. No infrastructure has been touched.

| Gate | Status | Reason | Required follow-up |
|---|---|---|---|
| G02 | PENDING | Mixed-version transition review incomplete | PAM lead to obtain applicable vendor guidance and peer review |
| G05 | FAIL | Recovery rehearsal did not meet the test objective | Recovery owner to investigate and repeat authorized rehearsal |
| G12 | PENDING | UAT owner unavailable | Change manager to arrange owner and acceptance window |
| Remaining 9 | PASS | Synthetic attestations | Retain evidence, revalidate if conditions change |

Use [hold.csv](../sample-data/hold.csv). The evaluator returns HOLD (9 PASS, 1 FAIL, 2 PENDING, exit 2).

**Decision:** Reschedule review, communicate scope and reason, preserve baseline and avoid any cutover. Do not change gate statuses merely to meet the planned window. Reassess after accepted evidence is supplied. All outcomes are fictional.
