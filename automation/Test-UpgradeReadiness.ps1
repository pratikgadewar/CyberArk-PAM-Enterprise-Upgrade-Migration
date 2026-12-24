<#
.SYNOPSIS
  Offline wrapper for the Python fictional-readiness evaluator.
.DESCRIPTION
  Reads synthetic CSV records and formats the JSON outcome. No network,
  live CyberArk service, credentials or deployment operations are used.
#>
[CmdletBinding()]
param(
    [string]$InputPath = (Join-Path $PSScriptRoot '../sample-data/ready.csv'),
    [string]$PythonCommand = 'python3'
)
$ErrorActionPreference = 'Stop'
if (-not (Get-Command $PythonCommand -ErrorAction SilentlyContinue)) {
    throw "Python command unavailable: $PythonCommand"
}
$inputFile = (Resolve-Path -LiteralPath $InputPath).Path
$evaluator = Join-Path $PSScriptRoot 'check_readiness.py'
$json = & $PythonCommand $evaluator $inputFile
$code = $LASTEXITCODE
if ($code -notin @(0, 2)) {
    Write-Error "Readiness evaluation failed (exit code $code)." -ErrorAction Continue
    exit 3
}
$result = ($json -join [Environment]::NewLine) | ConvertFrom-Json
$result.checks | Format-Table gate_id, status, evidence_id, check -AutoSize
Write-Host ("Decision: {0} | PASS={1} FAIL={2} PENDING={3}" -f $result.decision, $result.counts.PASS, $result.counts.FAIL, $result.counts.PENDING)
Write-Host "Fictional offline exercise only; not approval to upgrade."
exit $code
