import tempfile
import unittest
from pathlib import Path

from sdlc.store import Store
from sdlc.projects import (
    create_project,
    add_requirement,
    transition,
)


class LifecycleValidationTests(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = Store(
            Path(self.temp.name) / "validation.db"
        )
        self.store.initialize()

        with self.store.transaction() as db:
            db.execute(
                "INSERT INTO accounts "
                "(id, username, password_hash) "
                "VALUES (?, ?, ?)",
                (1, "alice", "fixture"),
            )
            self.project = create_project(
                db, 1, "Platform", "Validation project"
            )
            self.req = add_requirement(
                db, 1, self.project,
                "Login", "Secure authentication"
            )

    def test_invalid_status_values(self):
        for status in (None, [], {}, 1, "", "unknown"):
            with self.subTest(status=status):
                with self.store.transaction() as db:
                    with self.assertRaises(ValueError):
                        transition(
                            db, 1, self.project,
                            self.req, status, 1
                        )

    def test_invalid_revision_values(self):
        for revision in (None, True, False, 0, -1, 1.0, "1"):
            with self.subTest(revision=revision):
                with self.store.transaction() as db:
                    with self.assertRaises(ValueError):
                        transition(
                            db, 1, self.project,
                            self.req, "approved", revision
                        )

    def test_valid_transition(self):
        with self.store.transaction() as db:
            result = transition(
                db, 1, self.project,
                self.req, "approved", 1
            )
            self.assertEqual(result, 2)

    def test_invalid_input_preserves_state(self):
        with self.store.transaction() as db:
            with self.assertRaises(ValueError):
                transition(
                    db, 1, self.project,
                    self.req, "unknown", 1
                )

            row = db.execute(
                "SELECT status, revision FROM requirements "
                "WHERE id = ?",
                (self.req,),
            ).fetchone()

            self.assertEqual(row["status"], "draft")
            self.assertEqual(row["revision"], 1)


if __name__ == "__main__":
    unittest.main()