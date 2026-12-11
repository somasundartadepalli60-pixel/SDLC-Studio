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

    def test_repeated_initialization(self):
        self.store.initialize()
        self.store.initialize()

        with self.store.transaction() as db:
            row = db.execute(
                "SELECT count(*) FROM projects WHERE id=?",
                (self.project,)
            ).fetchone()
            self.assertEqual(row[0], 1)

    def test_required_tables_exist(self):
        with self.store.transaction() as db:
            tables = {
                row[0] for row in db.execute(
                    "SELECT name FROM sqlite_master WHERE type='table'"
                )
            }
            self.assertTrue(
                {"accounts", "projects", "requirements"}.issubset(tables)
            )
