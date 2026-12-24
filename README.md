# CyberArk PAM Enterprise Upgrade & Migration Playbook

### Change readiness · Controlled migration · Recovery assurance

**Portfolio:** Pratik Gadewar  
**Role:** CyberArk PAM Consultant / IAM Engineer  
**Scope:** Independent reference project with synthetic examples

![Domain](https://img.shields.io/badge/Domain-CyberArk%20PAM-245A75)
![Focus](https://img.shields.io/badge/Focus-Upgrade%20%26%20Migration-188076)
![Tests](https://img.shields.io/badge/Python%20Tests-11%20Passed-16825D)
![Scope](https://img.shields.io/badge/Scope-Simulated%20Planning-D47A36)

## Project overview

A change-management and technical readiness portfolio for a self-hosted privileged access platform. It demonstrates how to collect dependency evidence, evaluate upgrade compatibility, plan controlled cutover, protect recoverability and prove that business workflows still work. The fictional scenarios reflect common responsibilities in PAM implementation and operations.

**Scope boundary:** No actual CyberArk software was installed, upgraded, connected to, or migrated for this project. No real host, credential, configuration, customer record, or production incident is included. This is not an executable vendor upgrade guide.

## Architecture and decision gates

![Conceptual PAM dependencies and upgrade gate flow](architecture/upgrade-reference.png)

[Architecture notes](architecture/README.md) explain the dependencies independently of the execution sequence. Actual component order, interim releases, supported topology, packages, security updates and recovery procedure must come from the applicable vendor documentation and approved change plan.

## Playbook

| Area | Documentation | Outcome |
|---|---|---|
| Discovery & readiness | [01 — Readiness](playbooks/01-readiness.md) | Inventory, evidence and supportability |
| Component planning | [02 — Upgrade plan](playbooks/02-component-upgrade-plan.md) | Per-component acceptance and sequencing decisions |
| Migration & cutover | [03 — Migration](playbooks/03-migration-cutover.md) | Rehearsal, reconciliation and cutover controls |
| Recovery & continuity | [04 — HA/DR and rollback](playbooks/04-ha-dr-rollback.md) | Recovery decision and verifiable service restoration |
| Validation & closure | [05 — UAT and hypercare](playbooks/05-validation-hypercare.md) | Functional checks and stakeholder acceptance |

## Simulated scenarios

- [A — Upgrade planning: readiness evidence complete](scenarios/A-upgrade-ready.md)
- [B — Migration held: compatibility, recovery and UAT gaps](scenarios/B-migration-hold.md)

Both scenarios are fictional and have not been executed against a real PAM platform. Local tests validate the readiness evaluator, not the underlying infrastructure.

## Offline readiness automation

The evaluator consumes fictional CSV attestations against 12 mandatory gates. It returns HOLD if any gate is failed or pending; REVIEW_READY indicates the input is complete for human review, never permission to perform a change.

| Fixture | Pass | Fail | Pending | Result |
|---|---:|---:|---:|---|
| [Ready](sample-data/ready.csv) | 12 | 0 | 0 | REVIEW_READY |
| [Hold](sample-data/hold.csv) | 9 | 1 | 2 | HOLD |

- [Python evaluator](automation/check_readiness.py)
- [PowerShell wrapper](automation/Test-UpgradeReadiness.ps1) — invokes the locally installed Python evaluator and formats results.
- [Run the demo](docs/Run-the-Demo.md)
- [Actual Python test results](docs/python-test-output.txt) — 11 passed
- [Ready JSON output](docs/ready-example.json) · [Hold JSON output](docs/hold-example.json)

PowerShell runtime execution is pending; the wrapper was not executed in the preparation environment.

## Reusable change-control templates

| Template | Purpose |
|---|---|
| [Readiness gate register](templates/readiness-blank.csv) | Offline fictional evidence input |
| [Inventory and dependency matrix](templates/inventory.csv) | Record versions and review responsibilities |
| [Change request](templates/change-request.md) | Approvals, impact and constraints |
| [Cutover and rollback decision record](templates/cutover-decision.md) | Decision ownership and checkpoints |
| [Validation matrix](templates/uat.csv) | Positive, negative and operational tests |
| [Handover and sign-off](templates/handover.md) | Closure, known issues and monitoring |

## Quick start

From the repository root, with Python 3.10+:

```bash
python3 -m unittest discover -s tests -v
python3 automation/check_readiness.py sample-data/ready.csv
python3 automation/check_readiness.py sample-data/hold.csv
```

A HOLD result deliberately returns exit code 2. No network requests or changes to a PAM service occur. For PowerShell, see [the demo guide](docs/Run-the-Demo.md).

## References and related projects

[Vendor documentation and scope notes](docs/References.md) are included to direct readers to release-specific guidance, not replace it.

- [End-to-End Enterprise PAM Lab](https://github.com/pratikgadewar/CyberArk-PAM-End-to-End-Enterprise-Lab)
- [Troubleshooting & RCA Handbook](https://github.com/pratikgadewar/CyberArk-PAM-Troubleshooting-RCA-Handbook)
- [REST API & PowerShell Automation Toolkit](https://github.com/pratikgadewar/CyberArk-PAM-REST-API-PowerShell-Automation)
