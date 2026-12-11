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

    def test_invalid_project_names(self):
        for name in (None, "", " ", 123, "x" * 121):
            with self.subTest(name=name):
                with self.store.transaction() as db:
                    with self.assertRaises(ValueError):
                        create_project(db, 1, name, "Description")

    def test_project_name_boundary(self):
        with self.store.transaction() as db:
            project = create_project(db, 1, "x" * 120, "Description")
            self.assertGreater(project, 0)
