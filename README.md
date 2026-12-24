# CyberArk PAM Enterprise Upgrade & Migration Playbook

### Change Readiness · Controlled Migration · Recovery Assurance

**Author:** Pratik Gadewar  
**Role:** CyberArk PAM Consultant / IAM Engineer  
**Experience:** 8+ Years in PAM and IAM  
**Scope:** Independent reference project with synthetic examples

![Domain](https://img.shields.io/badge/Domain-CyberArk%20PAM-245A75)
![Focus](https://img.shields.io/badge/Focus-Upgrade%20%26%20Migration-188076)
![Tests](https://img.shields.io/badge/Python%20Tests-11%20Passed-16825D)
![Scope](https://img.shields.io/badge/Scope-Simulated%20Planning-D47A36)
![PowerShell](https://img.shields.io/badge/PowerShell-Runtime%20Verified-16825D)

## Project Overview

A change-management and technical readiness portfolio for a self-hosted privileged access platform. It demonstrates dependency assessment, upgrade compatibility review, controlled migration planning, recovery assurance, rollback governance and post-change validation.

The fictional scenarios reflect common responsibilities in enterprise CyberArk PAM implementation and operations.

All 11 Python automated tests passed, and both PowerShell readiness scenarios were successfully executed on macOS.

**Scope boundary:** No actual CyberArk software was installed, upgraded, connected to, or migrated for this project. No customer information, production credentials or real infrastructure details are included.

## Architecture and Decision Gates

![Conceptual PAM dependencies and upgrade gate flow](architecture/upgrade-reference.png)

[Architecture Notes](architecture/README.md) explain the dependencies independently of the execution sequence.

Actual component order, interim releases, supported topology, security updates and recovery procedures must follow applicable vendor documentation and approved change plans.

## Enterprise Upgrade & Migration Playbooks

| Area | Documentation | Outcome |
|---|---|---|
| Discovery & Readiness | [01 — Readiness](playbooks/01-readiness.md) | Inventory, evidence and supportability |
| Component Planning | [02 — Upgrade Plan](playbooks/02-component-upgrade-plan.md) | Component acceptance and sequencing decisions |
| Migration & Cutover | [03 — Migration](playbooks/03-migration-cutover.md) | Rehearsal, reconciliation and controlled cutover |
| Recovery & Continuity | [04 — HA/DR and Rollback](playbooks/04-ha-dr-rollback.md) | Recovery decisions and service restoration planning |
| Validation & Closure | [05 — UAT and Hypercare](playbooks/05-validation-hypercare.md) | Functional checks and stakeholder acceptance |

## Simulated Upgrade & Migration Scenarios

- [Scenario A — Upgrade Readiness](scenarios/A-upgrade-ready.md)
- [Scenario B — Migration Hold](scenarios/B-migration-hold.md)

Both scenarios are fictional. Local tests validate the readiness evaluator, not the underlying CyberArk infrastructure.

## Offline Readiness Automation

The evaluator processes fictional CSV attestations against 12 mandatory readiness gates.

It returns HOLD when any gate is failed or pending. REVIEW_READY indicates readiness for human review, not authorization to perform a production change.

| Fixture | Pass | Fail | Pending | Result |
|---|---:|---:|---:|---|
| [Ready Scenario](sample-data/ready.csv) | 12 | 0 | 0 | REVIEW_READY |
| [Hold Scenario](sample-data/hold.csv) | 9 | 1 | 2 | HOLD |

### Automation Components

- [Python Readiness Evaluator](automation/check_readiness.py)
- [PowerShell Readiness Wrapper](automation/Test-UpgradeReadiness.ps1)
- [Run the Demo](docs/Run-the-Demo.md)
- [Python Automated Tests](tests/test_readiness.py)
- [Ready JSON Output](docs/ready-example.json)
- [Hold JSON Output](docs/hold-example.json)

The PowerShell wrapper invokes the locally installed Python evaluator and formats the readiness results.

## Verified Local Execution Results

**Execution Date:** 25 December 2026  
**Environment:** macOS, Python and PowerShell  
**Execution Scope:** Fictional Offline Readiness Validation

| Validation | Observed Result | Status |
|---|---|---|
| Python automated tests | 11/11 passed | PASS |
| PowerShell runtime verification | Successfully executed | PASS |
| Scenario A | 12 passed, 0 failed, 0 pending | REVIEW_READY |
| Scenario B | 9 passed, 1 failed, 2 pending | HOLD |
| Missing readiness evidence | Detected in automated tests | PASS |
| Invalid and duplicate gate validation | Detected in automated tests | PASS |

### Scenario B — Identified Readiness Gaps

| Gate | Validation Area | Status |
|---|---|---|
| G02 | Source/target compatibility and component sequence review | PENDING |
| G05 | Backup and recovery rehearsal | FAIL |
| G12 | Application owner and UAT availability | PENDING |

The evaluator correctly returned HOLD because mandatory readiness requirements were incomplete in the fictional dataset.

## Actual Execution Evidence

- [Python Test Results — 11 Passed](docs/evidence/python-test-results.txt)
- [PowerShell Readiness Scenario](docs/evidence/powershell-ready.txt)
- [PowerShell Hold Scenario](docs/evidence/powershell-hold.txt)
- [Original Python Test Output](docs/python-test-output.txt)

Both PowerShell scenarios produced the expected results without connecting to or modifying live CyberArk infrastructure.

## Reusable Change-Control Templates

| Template | Purpose |
|---|---|
| [Readiness Gate Register](templates/readiness-blank.csv) | Fictional offline evidence input |
| [Inventory and Dependency Matrix](templates/inventory.csv) | Version inventory and review responsibilities |
| [Change Request](templates/change-request.md) | Approvals, impact and constraints |
| [Cutover and Rollback Decision Record](templates/cutover-decision.md) | Decision ownership and checkpoints |
| [Validation Matrix](templates/uat.csv) | Positive, negative and operational tests |
| [Handover and Sign-Off](templates/handover.md) | Closure, known issues and monitoring |

## Technical Skills Demonstrated

- CyberArk PAM upgrade and migration planning
- Component compatibility assessment
- Enterprise change management
- Upgrade readiness validation
- HA/DR and business continuity planning
- Backup and recovery governance
- Rollback decision management
- PowerShell and Python automation
- Automated testing and evidence reporting
- UAT, hypercare and operational handover

## Quick Start

### Python Automated Testing

From the repository root, with Python 3.10 or newer:

```bash
python3 -m unittest discover -s tests -v
python3 automation/check_readiness.py sample-data/ready.csv
python3 automation/check_readiness.py sample-data/hold.csv
```

### PowerShell Readiness Validation

```bash
pwsh -NoProfile -File ./automation/Test-UpgradeReadiness.ps1 -InputPath ./sample-data/ready.csv

pwsh -NoProfile -File ./automation/Test-UpgradeReadiness.ps1 -InputPath ./sample-data/hold.csv
```

The HOLD scenario intentionally returns exit code 2. No network requests or changes to a PAM service occur.

For detailed instructions, see the [Demo Guide](docs/Run-the-Demo.md).

## Vendor References

[Vendor Documentation and Scope Notes](docs/References.md) provide references for version-specific compatibility and upgrade guidance.

## Related Portfolio Projects

- [End-to-End CyberArk PAM Enterprise Lab](https://github.com/pratikgadewar/CyberArk-PAM-End-to-End-Enterprise-Lab)
- [CyberArk Troubleshooting & RCA Handbook](https://github.com/pratikgadewar/CyberArk-PAM-Troubleshooting-RCA-Handbook)
- [REST API & PowerShell Automation Toolkit](https://github.com/pratikgadewar/CyberArk-PAM-REST-API-PowerShell-Automation)

## Security and Scope

This project is an independent educational and professional reference portfolio. All examples, readiness attestations and scenarios are fictional.

The project does not perform live CyberArk upgrades, migrations, failover, recovery or infrastructure modifications.

Actual production changes require release-specific vendor procedures, validated recovery plans, authorized access, security review and approved organizational change controls.
