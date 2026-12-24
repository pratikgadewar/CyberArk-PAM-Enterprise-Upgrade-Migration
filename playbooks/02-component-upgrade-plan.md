# Component upgrade planning

The approved execution order must be obtained from release-specific vendor documentation for the precise current and target versions, topology and recovery design. This table is deliberately not an upgrade sequence. It lists planning dependencies and checkpoints rather than installation steps.

| Component | Confirm before the change | Acceptance evidence after its approved checkpoint |
|---|---|---|
| Digital Vault | Exact release path; supported recovery method; integrity and protected backup/restore evidence | Stable service health; authorized access; validation of audit/data integrity |
| HA/DR Vault | Topology, mixed-version support, replication status, agreed RPO/RTO | Replication accepted by owner; continuity controls restored; no conflicting service authority |
| PVWA | Supported deployment platform, certificates, authentication dependencies and compatible clients | Supported portal health; login and role-scoped access; audit continuity |
| CPM | Supported platforms/plugins; scheduled rotation impact; baseline backlog | Approved lab operations on representative test targets; predictable backlog and monitoring |
| PSM | Connection-component compatibility, approved test targets and session impact | Approved test connection; session recording; access restrictions enforced |
| CP/CCP | Separate Credential Provider compatibility and application dependencies | Synthetic authorized retrieval and rejection of unauthorized test request; app-owner sign-off |

## Change execution record

Use the official step identifier or approved internal runbook reference for each step; identify executor and witness, expected versus observed outcome, time and rollback decision point. Technical steps, packages and commands are intentionally not supplied by this portfolio.

At each checkpoint:
- Confirm preceding validation has passed and the remaining change window is adequate.
- Record observations in an authorized evidence store; report progress to the change lead.
- If an unexpected failure occurs, stop moving to further components, preserve diagnostic evidence, compare against the accepted baseline, and escalate.
- Resume only after review and explicit authorization. Do not disable security controls to make a test pass.

## Completion

Require representative cross-component validation, application acceptance and recovery readiness before business handover. See [UAT and hypercare](05-validation-hypercare.md).
