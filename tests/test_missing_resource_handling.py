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

    def test_missing_project_denied(self):
        with self.store.transaction() as db:
            with self.assertRaises(AccessDenied):
                require_owner(db, 1, -1)

    def test_missing_requirement_denied(self):
        with self.store.transaction() as db:
            with self.assertRaises(AccessDenied):
                transition(
                    db, 1, self.project, -1, "approved", 1
                )
