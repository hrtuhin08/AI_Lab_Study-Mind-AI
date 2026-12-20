import unittest
from datetime import datetime
import database as db
import tempfile
from pathlib import Path
from csp_solver import solve
from pdf_download import pdf
from csv_download import csv_data


class PlannerTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2026, 12, 19, 18, 30)
        self.settings = dict(
            hours=[18, 19, 20], limit=2, off=[], blocked=["2026-12-20"]
        )
        self.task = dict(name="AI", due="2026-12-22", hours=4, difficulty=5)

    def test_constraints(self):
        rows, checks = solve([self.task], self.settings, self.now)
        self.assertEqual(len(rows), 4)
        self.assertEqual(rows[0]["Time"], "19:00 - 20:00")
        self.assertEqual(rows[-1]["Date"], "2026-12-21")
        self.assertEqual(len(set((r["Date"], r["Time"]) for r in rows)), 4)
        self.assertTrue(pdf(rows).startswith(b"%PDF"))
        self.assertIn(b"AI", csv_data(rows))

    def test_early_shortage(self):
        rows, checks = solve(
            [dict(self.task, due="2026-12-20"), dict(self.task, due="2026-12-29")],
            self.settings,
            self.now,
        )
        self.assertFalse(rows)
        self.assertEqual(checks[0]["Shortfall (h)"], 2)
        self.assertEqual(checks[-1]["Shortfall (h)"], 0)

    def test_accounts(self):
        with tempfile.TemporaryDirectory() as folder:
            self.addCleanup(setattr, db, "DB", db.DB)
            db.DB = Path(folder) / "test.db"
            db.init_db()
            mail = "student@example.org"
            pw = "test-only-123"
            code = db.register("Student", mail, pw, pw)
            uid, v = db.login(mail, pw)
            db.add_plan(uid, "Today", {"rows": []})
            db.register("Other", "other@example.org", pw, pw)
            other, _ = db.login("other@example.org", pw)
            self.assertFalse(db.history(other))
            pid = db.history(uid)[0]["id"]
            self.assertIsNone(db.plan(other, pid))
            db.remove(other, pid)
            self.assertIsNotNone(db.plan(uid, pid))
            new = pw + "x"
            db.reset(mail, code, new, new)
            self.assertIsNone(db.student(uid, v))
            with self.assertRaises(ValueError):
                db.login(mail, pw)
            with self.assertRaises(ValueError):
                db.reset(mail, code, pw, pw)
            self.assertEqual(db.login(mail, new)[0], uid)
