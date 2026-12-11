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

    def test_invalid_requirement_titles(self):
        for title in (None, "", " ", 123, "x" * 201):
            with self.subTest(title=title):
                with self.store.transaction() as db:
                    with self.assertRaises(ValueError):
                        add_requirement(db, 1, self.project, title, "Description")

    def test_requirement_title_boundary(self):
        with self.store.transaction() as db:
            req = add_requirement(db, 1, self.project, "x" * 200, "Description")
            self.assertGreater(req, 0)
