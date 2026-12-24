"""Offline demonstration: evaluate synthetic gate attestations, never a live PAM."""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

GATES = {
    "G01": "Inventory and dependencies signed off",
    "G02": "Supported source/target path and component sequence reviewed",
    "G03": "Platform, patch and security requirements reviewed",
    "G04": "Non-production rehearsal completed",
    "G05": "Backup and recovery rehearsal accepted",
    "G06": "HA/DR health and recovery objectives reviewed",
    "G07": "Business impact and communications approved",
    "G08": "Change approval and execution ownership recorded",
    "G09": "Rollback decision point and recovery plan approved",
    "G10": "Functional and negative test plan accepted",
    "G11": "Monitoring and operational baseline recorded",
    "G12": "Application owners and UAT availability confirmed",
}
FIELDS = ["gate_id", "status", "evidence_id"]
STATUSES = {"PASS", "FAIL", "PENDING"}

def evaluate(path):
    entries = {}
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, strict=True)
        if reader.fieldnames != FIELDS:
            raise ValueError("Expected exactly these columns: " + ", ".join(FIELDS))
        for row in reader:
            if None in row or any(row[k] is None for k in FIELDS):
                raise ValueError("Invalid row shape")
            gate, status, evidence = (row[k].strip() for k in FIELDS)
            if gate not in GATES or gate in entries:
                raise ValueError(f"Unknown or repeated gate: {gate}")
            if status not in STATUSES:
                raise ValueError(f"Invalid status for {gate}")
            if (status == "PASS" and not evidence) or (evidence and not re.fullmatch(r"DEMO-[A-Z0-9-]{1,40}", evidence)):
                raise ValueError(f"Only fictional DEMO evidence IDs are accepted: {gate}")
            entries[gate] = (status, evidence)
    if missing := set(GATES) - set(entries):
        raise ValueError("Missing gates: " + ", ".join(sorted(missing)))
    checks = [{"gate_id": g, "check": label, "status": entries[g][0],
               "evidence_id": entries[g][1]} for g, label in GATES.items()]
    counts = {s: sum(c["status"] == s for c in checks) for s in sorted(STATUSES)}
    return {"scope": "FICTIONAL OFFLINE DEMO; attestations only",
            "decision": "REVIEW_READY" if counts["PASS"] == len(GATES) else "HOLD",
            "counts": counts, "checks": checks}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        report = evaluate(args.input)
    except (OSError, UnicodeError, csv.Error, ValueError) as exc:
        print(f"INVALID INPUT: {exc}", file=sys.stderr)
        return 3
    print(json.dumps(report, indent=2))
    return 0 if report["decision"] == "REVIEW_READY" else 2

if __name__ == "__main__":
    sys.exit(main())
