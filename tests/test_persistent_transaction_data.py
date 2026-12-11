import sqlite3
import tempfile
import unittest
from pathlib import Path

from sdlc.store import Store
from sdlc.projects import (
    bounded_text,
    create_project,
    add_requirement,
    require_owner,
    transition,
    AccessDenied,
    RevisionConflict,
)


class ServiceRegressionTests(unittest.TestCase):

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

    def test_committed_project_survives_reopening(self):
        reopened = Store(Path(self.temp.name) / "test.db")
        with reopened.transaction() as db:
            row = require_owner(db, 1, self.project)
            self.assertEqual(row["name"], "Platform")

    def test_committed_transition_survives_reopening(self):
        with self.store.transaction() as db:
            transition(
                db, 1, self.project, self.req, "approved", 1
            )

        reopened = Store(Path(self.temp.name) / "test.db")
        with reopened.transaction() as db:
            row = db.execute(
                "SELECT status,revision FROM requirements WHERE id=?",
                (self.req,)
            ).fetchone()
            self.assertEqual(row["status"], "approved")
            self.assertEqual(row["revision"], 2)
