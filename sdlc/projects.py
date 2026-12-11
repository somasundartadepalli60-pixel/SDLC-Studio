"""Project ownership and requirements lifecycle service."""
class AccessDenied(Exception):
    pass

class RevisionConflict(Exception):
    pass

TRANSITIONS = {'draft': {'approved'}, 'approved': {'draft', 'implemented'},
               'implemented': {'approved', 'verified'}, 'verified': {'implemented'}}

def bounded_text(value, maximum):
    if not isinstance(value, str) or not value.strip() or len(value) > maximum:
        raise ValueError('Invalid text')
    return value.strip()

def create_project(db, actor, name, description):
    return db.execute('INSERT INTO projects(name,description,owner) VALUES(?,?,?)',
                      (bounded_text(name,120), bounded_text(description,4000),actor)).lastrowid

def require_owner(db, actor, project):
    row = db.execute('SELECT * FROM projects WHERE id=? AND owner=?',(project,actor)).fetchone()
    if row is None:
        raise AccessDenied('Project unavailable')
    return row

def add_requirement(db, actor, project, title, description):
    require_owner(db,actor,project)
    return db.execute('INSERT INTO requirements(project_id,title,description) VALUES(?,?,?)',
                      (project,bounded_text(title,200),bounded_text(description,8000))).lastrowid

def transition(db, actor, project, requirement, status, revision):
    if not isinstance(status, str) or status not in TRANSITIONS:
        raise ValueError('Invalid lifecycle status')
    if type(revision) is not int or revision < 1:
        raise ValueError('Invalid revision')
    require_owner(db,actor,project)
    row = db.execute('SELECT * FROM requirements WHERE id=? AND project_id=?',(requirement,project)).fetchone()
    if row is None:
        raise AccessDenied('Requirement unavailable')
    if row['revision'] != revision:
        raise RevisionConflict('Stale revision')
    if status not in TRANSITIONS[row['status']]:
        raise ValueError('Invalid lifecycle transition')
    cursor = db.execute(
        'UPDATE requirements SET status=?, revision=revision+1 '
        'WHERE id=? AND project_id=? AND revision=?',
        (status, requirement, project, revision)
    )
    if cursor.rowcount != 1:
        raise RevisionConflict('Stale revision')
    return revision+1
