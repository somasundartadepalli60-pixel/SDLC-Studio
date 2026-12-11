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

    def test_project_whitespace_normalization(self):
        with self.store.transaction() as db:
            project = create_project(
                db, 1, "  New project  ", "  Description  "
            )
            row = require_owner(db, 1, project)
            self.assertEqual(row["name"], "New project")
            self.assertEqual(row["description"], "Description")

    def test_internal_spaces_preserved(self):
        self.assertEqual(
            bounded_text("  Alpha  Beta  ", 30),
            "Alpha  Beta"
        )
