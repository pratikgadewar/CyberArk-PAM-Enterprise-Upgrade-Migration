# HA/DR, recovery readiness and rollback governance

## Plan before change

Document approved topology, recovery objective targets, protected recovery artifacts, restore rehearsal evidence, service authority and names of decision owners. RTO (time to restore) and RPO (acceptable data loss measured in time) must come from the agreed continuity plan. Replication and backup are not interchangeable; do not assume either alone proves recovery is possible.

No failover, failback, recovery, backup or restore commands are provided. Actual actions must follow the release-specific supported procedure and controlled access arrangements. Do not attempt a downgrade or blindly revert infrastructure snapshots.

## Trigger matrix (illustrative, not operational thresholds)

| Observation | Decision | Owner |
|---|---|---|
| Unsupported upgrade transition or missing recovery evidence | HOLD before start | Change manager / PAM lead |
| Unexpected component failure or unexpected data discrepancy | Pause, preserve evidence, escalate | Change lead |
| Loss of required access enforcement or recording | Escalate to security and incident owners; do not bypass controls | Security owner |
| Recovery objective at risk or deadline approaching | Decide on approved recovery path; no improvised rollback | Incident/change lead |
| Recovery checks pass | Seek independent verification and business acceptance | Recovery and application owners |

## Recovery verification

- Confirm the agreed authoritative environment and data consistency.
- Validate service, replication, security controls and authorized operations against accepted baseline.
- Confirm dependent applications, audit events, monitoring and customer/business communication.
- Record actual time and evidence, remaining exceptions and prevention actions. Do not claim RTO/RPO achievement without observed evidence.

Use the [decision record](../templates/cutover-decision.md). Recovery is a decision, not a generic reverse list of upgrade steps.
