# Upgrade readiness assessment

## Objective

Establish a defensible change scope with current versions, topology, dependencies and accepted recovery evidence. This is the pre-change evidence collection phase; no product operations are specified.

## Evidence collection

1. Inventory every component, including passive/recovery instances and dependent clients; capture exact installed build/patch and platform within the authorized inventory system. Use the [inventory template](../templates/inventory.csv), not real inventory in this public project.
2. Have the platform owner review the actual supported upgrade path (including interim versions), mixed-version window constraints, component exceptions, OS/database requirements, certificates and current release notes. Reference the applicable documentation revision, reviewer and date.
3. Agree on maintenance window, service owners, dependent applications, approved test targets, security control coverage and business recovery objectives. Record baseline success/error rates without revealing secrets.
4. Rehearse the vendor-approved plan in a representative isolated environment. Record elapsed time, functional acceptance, restore method and unresolved deviations.
5. Review recovery evidence, not merely the existence of a backup; establish protected access, retention and restore rehearsal under security ownership.
6. Check HA/DR topology and replication state; have the recovery owner accept current health and recovery objectives. Do not proceed with unexplained replication or data-integrity concerns.
7. Obtain change approval, rollback decision point, communication ownership, validation test owners, monitoring baseline and application-owner availability.

## Mandatory gates

| ID | Evidence to accept | Accountable role |
|---|---|---|
| G01 | Inventory & dependencies | Platform owner |
| G02 | Release path, compatibility and approved sequence | PAM engineer |
| G03 | OS/platform, patch, security review | Platform/security owners |
| G04 | Representative rehearsal record | Test lead |
| G05 | Accepted recovery rehearsal | Recovery owner |
| G06 | HA/DR and recovery objectives | Continuity owner |
| G07 | Impact and communications | Business owner |
| G08 | Approved change and named executors | Change manager |
| G09 | Agreed rollback threshold, latest decision point and procedure | Incident/change lead |
| G10 | Functional and denial-path test plan | QA lead |
| G11 | Monitoring baseline | Operations lead |
| G12 | UAT availability and app-owner acceptance criteria | Application owner |

Every gate is necessary in this exercise; FAIL/PENDING blocks review readiness. Evidence IDs in the demo are merely fictional attestations and cannot establish technical truth.

## Review

Use the [change request](../templates/change-request.md) and [offline evaluator](../docs/Run-the-Demo.md). For real work, perform an independent technical review and obtain actual approvals. Human approval is required even if all demo checks pass.
