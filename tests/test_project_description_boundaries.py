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

    def test_maximum_description(self):
        with self.store.transaction() as db:
            project = create_project(db, 1, "Boundary", "x" * 4000)
            row = db.execute(
                "SELECT description FROM projects WHERE id=?",
                (project,)
            ).fetchone()
            self.assertEqual(len(row["description"]), 4000)

    def test_invalid_descriptions(self):
        for value in (None, "", " ", 123, "x" * 4001):
            with self.subTest(value=value):
                with self.store.transaction() as db:
                    with self.assertRaises(ValueError):
                        create_project(db, 1, "Invalid", value)
