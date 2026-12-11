import tempfile
import unittest
from pathlib import Path
from sdlc.store import Store
from sdlc.projects import create_project, add_requirement, transition, AccessDenied, RevisionConflict

class ProjectTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = Store(Path(self.temp.name)/'test.db')
        self.store.initialize()
        with self.store.transaction() as db:
            db.executemany('INSERT INTO accounts(id,username,password_hash) VALUES(?,?,?)',[(1,'alice','fixture'),(2,'bob','fixture')])
            self.project = create_project(db,1,'Platform','Development platform')
            self.req = add_requirement(db,1,self.project,'Login','Secure login')

    def test_lifecycle(self):
        with self.store.transaction() as db:
            for revision,status in enumerate(['approved','implemented','verified'],1):
                self.assertEqual(transition(db,1,self.project,self.req,status,revision),revision+1)

    def test_isolation(self):
        with self.store.transaction() as db:
            with self.assertRaises(AccessDenied):
                add_requirement(db,2,self.project,'Other','Unauthorized')

    def test_stale_revision(self):
        with self.store.transaction() as db:
            transition(db,1,self.project,self.req,'approved',1)
            with self.assertRaises(RevisionConflict):
                transition(db,1,self.project,self.req,'implemented',1)

    def test_invalid_transition(self):
        with self.store.transaction() as db:
            with self.assertRaises(ValueError):
                transition(db,1,self.project,self.req,'verified',1)

    def test_rollback(self):
        with self.assertRaises(RuntimeError):
            with self.store.transaction() as db:
                add_requirement(db,1,self.project,'Temporary','Rollback')
                raise RuntimeError()
        with self.store.transaction() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM requirements').fetchone()[0],1)
