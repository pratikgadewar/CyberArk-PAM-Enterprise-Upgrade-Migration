import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "automation"))
from check_readiness import evaluate, GATES, FIELDS

class TestReadiness(unittest.TestCase):
    def test_ready(self):
        result = evaluate(ROOT / "sample-data/ready.csv")
        self.assertEqual(result["decision"], "REVIEW_READY")
        self.assertEqual(result["counts"], {"PASS":12, "FAIL":0, "PENDING":0})

    def test_hold(self):
        result = evaluate(ROOT / "sample-data/hold.csv")
        self.assertEqual(result["decision"], "HOLD")
        self.assertEqual(result["counts"], {"PASS":9,"FAIL":1,"PENDING":2})

    def test_blank_template_holds(self):
        self.assertEqual(evaluate(ROOT / "templates/readiness-blank.csv")["counts"]["PENDING"], 12)

    def check_invalid(self, rows, fields=FIELDS):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "example.csv"
            with p.open("w", newline="") as f:
                w = csv.writer(f); w.writerow(fields); w.writerows(rows)
            with self.assertRaises(ValueError): evaluate(p)

    def rows(self):
        return [[g, "PASS", "DEMO-TEST-"+g] for g in GATES]

    def test_duplicate_gate(self):
        rows = self.rows(); self.check_invalid(rows+[rows[0]])

    def test_missing_gate(self):
        self.check_invalid(self.rows()[:-1])

    def test_unknown_gate(self):
        rows = self.rows(); rows[0][0] = "G99"; self.check_invalid(rows)

    def test_missing_pass_evidence(self):
        rows = self.rows(); rows[0][2] = ""; self.check_invalid(rows)

    def test_non_demo_evidence(self):
        rows = self.rows(); rows[0][2] = "customer-ticket"; self.check_invalid(rows)

    def test_unknown_status(self):
        rows = self.rows(); rows[0][1] = "APPROVED"; self.check_invalid(rows)

    def test_extra_column(self):
        self.check_invalid([r+["value"] for r in self.rows()], FIELDS+["extra"])

    def test_cli_exit_codes(self):
        for name, expected in [("ready",0),("hold",2),("not-found",3)]:
            run = subprocess.run([sys.executable, str(ROOT/"automation/check_readiness.py"),
                                  str(ROOT/f"sample-data/{name}.csv")],
                                 capture_output=True, text=True)
            self.assertEqual(run.returncode, expected)
            if expected in (0,2): self.assertIn(json.loads(run.stdout)["decision"], ("REVIEW_READY","HOLD"))
            else: self.assertIn("INVALID INPUT",run.stderr)

if __name__ == "__main__":
    unittest.main()
