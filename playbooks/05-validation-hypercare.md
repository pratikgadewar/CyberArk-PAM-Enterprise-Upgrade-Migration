# Post-change validation, hypercare and handover

## Acceptance strategy

Baseline and post-change observations must use the same authorized test definitions and comparable scope. Test expected success and expected denial. Representative synthetic test identities should have explicit permission to test; do not publish logs, credentials or screenshots with actual data.

| Domain | Example acceptance evidence |
|---|---|
| Vault and PVWA | Authorized login and access to intended test Safe; denied unauthorized Safe access; audit event |
| CPM | Expected result for approved test account operations; platform coverage; queued work compared with baseline |
| PSM | Approved test connection; recording/authorized review; denied unauthorized access |
| CP/CCP | Authorized application retrieval succeeds without exposing secret in evidence; unauthorized request rejected |
| Continuity | Health/replication review; supported recovery readiness validated by owner |
| Integrations and operations | Identity integration, monitoring delivery, incident routing, operational handoff |

Use the [UAT matrix](../templates/uat.csv) to record expected/observed results, evidence identifiers and owners. All required failures need an authorized resolution or hold, not silent exclusion.

## Hypercare

Agree a monitoring period based on actual risk and business needs. Observe login and session success, password management processing, replication, app integration and incident queue using approved telemetry. Track deviations against baseline and assign each issue an owner, priority and review time.

## Closure

Complete [handover/sign-off](../templates/handover.md); retain authorized evidence and approvals, confirm updated configuration inventory and supported operating procedures. Record residual risks and incident/escalation arrangements. No real test has been performed by this reference playbook.
