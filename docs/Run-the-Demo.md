# Run the Offline Readiness Demo

## Requirements

- Python 3.10+ (standard library)
- PowerShell 7+ for the reporting wrapper
- No CyberArk installation required
- No credentials, network access or external dependencies required

Open Terminal in the repository root. On Windows, use your installed Python command (e.g. python).

## Python Automated Testing

```bash
python3 -m unittest discover -s tests -v
python3 automation/check_readiness.py sample-data/ready.csv
python3 automation/check_readiness.py sample-data/hold.csv
```

All 11 automated Python tests were successfully executed.

## PowerShell Readiness Validation

### Scenario A — Ready for Human Review

```bash
pwsh -NoProfile -File ./automation/Test-UpgradeReadiness.ps1 -InputPath ./sample-data/ready.csv
```

Expected and observed result:

```text
Decision: REVIEW_READY | PASS=12 FAIL=0 PENDING=0
```

### Scenario B — Change on Hold

```bash
pwsh -NoProfile -File ./automation/Test-UpgradeReadiness.ps1 -InputPath ./sample-data/hold.csv
```

Expected and observed result:

```text
Decision: HOLD | PASS=9 FAIL=1 PENDING=2
```

On Windows, supply `-PythonCommand python` if needed.

The wrapper calls the same Python evaluator, formats the results and returns its decision exit code.

## Exit Codes

| Exit Code | Meaning |
|---|---|
| 0 | Ready for human review |
| 2 | Intentional change hold |
| 3 | Invalid input |

No output files are generated unless stdout is redirected.

## Verified Execution Results

**Execution Date:** 25 December 2026  
**Environment:** macOS, Python and PowerShell

| Test | Observed Result |
|---|---|
| Python automated tests | 11/11 passed |
| PowerShell runtime | Successfully verified |
| Scenario A | REVIEW_READY |
| Scenario B | HOLD |

Both fictional readiness scenarios returned the expected results.

## Actual Execution Evidence

- [Python Test Results — 11 Passed](evidence/python-test-results.txt)
- [PowerShell Ready Scenario](evidence/powershell-ready.txt)
- [PowerShell Hold Scenario](evidence/powershell-hold.txt)
- [Original Python Test Output](python-test-output.txt)

## Input Contract

The evaluation requires exactly 12 gate IDs, G01 through G12.

Required columns:

- gate_id
- status
- evidence_id

Each gate ID must appear exactly once.

Supported statuses:

- PASS
- FAIL
- PENDING

Every PASS requires a fictional DEMO-prefixed evidence ID.
Blank evidence IDs are permitted for failed or pending rows.

See the [Blank Readiness Register](../templates/readiness-blank.csv).

The evaluator does not substantiate attestations or verify
vendor compatibility. A PASS entry represents an input
attestation, not an actual infrastructure check.

## Security and Scope

All tests were executed offline using fictional data.

No live CyberArk infrastructure was connected to,
upgraded, migrated or modified.

REVIEW_READY indicates readiness for human review,
not approval to execute a production change.

Do not publish real credentials, internal hostnames,
customer data or production change evidence.
