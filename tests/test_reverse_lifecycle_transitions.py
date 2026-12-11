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

    def test_approved_to_draft(self):
        with self.store.transaction() as db:
            transition(db, 1, self.project, self.req, "approved", 1)
            result = transition(db, 1, self.project, self.req, "draft", 2)
            self.assertEqual(result, 3)

    def test_verified_to_implemented(self):
        with self.store.transaction() as db:
            transition(db, 1, self.project, self.req, "approved", 1)
            transition(db, 1, self.project, self.req, "implemented", 2)
            transition(db, 1, self.project, self.req, "verified", 3)
            result = transition(db, 1, self.project, self.req, "implemented", 4)
            self.assertEqual(result, 5)
