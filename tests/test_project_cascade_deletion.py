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

    def test_project_deletion_removes_requirements(self):
        with self.store.transaction() as db:
            db.execute(
                "DELETE FROM projects WHERE id=?",
                (self.project,)
            )
            row = db.execute(
                "SELECT count(*) FROM requirements WHERE project_id=?",
                (self.project,)
            ).fetchone()
            self.assertEqual(row[0], 0)

    def test_cascade_preserves_unrelated_project(self):
        with self.store.transaction() as db:
            other = create_project(db, 2, "Other", "Other project")
            req = add_requirement(db, 2, other, "Search", "Search items")
            db.execute(
                "DELETE FROM projects WHERE id=?",
                (self.project,)
            )
            row = db.execute(
                "SELECT id FROM requirements WHERE id=?",
                (req,)
            ).fetchone()
            self.assertIsNotNone(row)
