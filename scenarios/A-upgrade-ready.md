# Scenario A — Fictional upgrade planning exercise

**Scenario:** A hypothetical self-hosted platform plans a transition from the 13.2 release family toward 14.2. These numbers illustrate documentation research, not an approved current upgrade recommendation. The candidate path, patches, prerequisites, lifecycle and exact component order must be independently validated for a real estate.

**Assumptions:** Supported path and dependencies reviewed, a representative rehearsal accepted, recovery evidence reviewed, business owners available and the change control decision point agreed. Every evidence identifier is invented.

| Phase | Fictional evidence |
|---|---|
| Inventory | DEMO-READY-G01 |
| Compatibility review | DEMO-READY-G02 |
| Recovery acceptance | DEMO-READY-G05 |
| Approved change | DEMO-READY-G08 |
| Rollback decision | DEMO-READY-G09 |
| UAT owner confirmation | DEMO-READY-G12 |

Use [ready.csv](../sample-data/ready.csv). The offline evaluator returns REVIEW_READY (12 PASS). It proves only that fictional assertions meet the demo schema, not that an actual change is safe or authorized.

**Discussion:** Ask how to handle an unexpected component dependency; why compatibility is distinct from an upgrade sequence; and why a recovery plan requires proof and approval.
