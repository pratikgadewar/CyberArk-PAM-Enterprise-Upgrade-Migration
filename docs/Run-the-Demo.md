# Run the offline readiness demo

## Requirements

Python 3.10+ (standard library). Optional PowerShell 7+ for the reporting wrapper. No credentials, CyberArk installation, network access or external dependencies.

Open Terminal in the repository root. On Windows use your installed Python command (e.g. python).

```bash
python3 -m unittest discover -s tests -v
python3 automation/check_readiness.py sample-data/ready.csv
python3 automation/check_readiness.py sample-data/hold.csv
```

Expected outcomes: REVIEW_READY (12 PASS) and HOLD (9 PASS, 1 FAIL, 2 PENDING). Exit codes: 0 = ready for human review; 2 = intentional hold; 3 = invalid input. No output files are written unless you redirect stdout.

## PowerShell wrapper

```bash
pwsh -NoProfile -File ./automation/Test-UpgradeReadiness.ps1 -InputPath ./sample-data/ready.csv
pwsh -NoProfile -File ./automation/Test-UpgradeReadiness.ps1 -InputPath ./sample-data/hold.csv
```

On Windows supply `-PythonCommand python` if needed. The wrapper calls the same Python evaluator and displays a formatted table, returning its decision exit code. Runtime testing for the PowerShell wrapper was not possible during preparation because pwsh was unavailable; execute locally and record the observed results.

## Input contract

Exactly 12 required gate IDs (G01 through G12); columns gate_id,status,evidence_id. Each ID must appear once. Accept only PASS, FAIL, PENDING. Every PASS needs a fictional DEMO-prefixed evidence ID; blanks are permitted for failed or pending rows. See [blank register](../templates/readiness-blank.csv). The evaluator does not substantiate attestations or verify vendor compatibility. A PASS entry is an input, not a performed infrastructure check.

Use only fictional values. Do not publish actual change evidence, internal hosts or approval identifiers. See [Python test output](python-test-output.txt) for recorded results.
