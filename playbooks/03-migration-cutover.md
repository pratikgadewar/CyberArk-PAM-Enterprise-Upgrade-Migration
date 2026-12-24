# Migration and cutover planning

## Choose a supported approach

Compare in-place upgrade, supported host replacement and vendor-supported migration options against downtime, scope, topology, data integrity, operational ownership and recovery requirements. Record the selected approach and the source-specific vendor support reference. Never assume a new host and a copied database constitute a valid migration.

| Question | Acceptable planning evidence |
|---|---|
| What moves? | Approved scope of platform metadata, configuration, identity integrations and dependent services |
| Who owns writes? | Explicit authoritative service and approved method for preventing conflicting updates during transition |
| What changes? | Reviewed differences between baseline and target, including approved identity, names, trust and monitoring configuration |
| How is continuity preserved? | Agreed recovery objectives, authorized rehearsal and expected business impact |
| How is completeness judged? | Sanitized inventory totals, security-role equivalence, representative access and application checks |
| When can we stop or revert? | Documented decision deadline and supported recovery path with owner |

## Change gates

- **Pre-cutover:** reconcile inventory baseline, approve scope and integration test plan, review outstanding changes, confirm recovery readiness.
- **Cutover:** follow the authorized vendor-supported procedure only. Account for who owns service traffic and processing at each step. Maintain a change log and stop on unexplained inconsistencies.
- **Post-cutover:** verify agreed inventory and access-policy equivalence, replication, monitoring, authorized functional tests and absence of unexpected denied or over-permissive access. Use aggregate counts without exposing account details.
- **Old environment:** retire only after approval, retention review and a supported end-state decision. Do not independently delete recovery material.

If discrepancy or loss of control is detected, stop change progression and escalate under the [recovery decision framework](04-ha-dr-rollback.md). Never route both environments as concurrently authoritative unless the supported design explicitly permits it.
