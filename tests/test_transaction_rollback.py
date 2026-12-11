import sqlite3
import tempfile
import unittest
from pathlib import Path

from sdlc.store import Store
from sdlc.projects import (
    create_project,
    add_requirement,
    transition,
    require_owner,
    AccessDenied,
    RevisionConflict,
)


class EngineeringRegressionTests(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = Store(Path(self.temp.name) / "test.db")
        self.store.initialize()

        with self.store.transaction() as db:
            db.executemany(
                "INSERT INTO accounts(id,username,password_hash) VALUES(?,?,?)",
                [(1, "alice", "fixture"), (2, "bob", "fixture")]
            )
            self.project = create_project(
                db, 1, "Platform", "Development platform"
            )
            self.req = add_requirement(
                db, 1, self.project, "Login", "Secure login"
            )

    def test_project_creation_rollback(self):
        with self.assertRaises(RuntimeError):
            with self.store.transaction() as db:
                create_project(db, 1, "Temporary", "Rollback")
                raise RuntimeError("Rollback")

        with self.store.transaction() as db:
            row = db.execute(
                "SELECT count(*) FROM projects WHERE name=?",
                ("Temporary",)
            ).fetchone()
            self.assertEqual(row[0], 0)

    def test_transition_rollback(self):
        with self.assertRaises(RuntimeError):
            with self.store.transaction() as db:
                transition(db, 1, self.project, self.req, "approved", 1)
                raise RuntimeError("Rollback")

        with self.store.transaction() as db:
            row = db.execute(
                "SELECT status,revision FROM requirements WHERE id=?",
                (self.req,)
            ).fetchone()
            self.assertEqual(row["status"], "draft")
            self.assertEqual(row["revision"], 1)
