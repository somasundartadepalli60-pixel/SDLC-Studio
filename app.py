import os, secrets, hashlib, time, re
from pathlib import Path
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from argon2 import PasswordHasher
from argon2.exceptions import VerificationError
from sdlc.store import Store
from sdlc.projects import create_project, require_owner, AccessDenied

ROOT = Path(__file__).parent
MODULES = ('requirements','risks','planning','resources','sprints','architecture','schemas','uml','documentation','source','reviews','dependencies','tasks','tests','defects','quality','builds','releases','deployments','maintenance')
class Credentials(BaseModel):
    username: str = Field(pattern=r'^[a-zA-Z0-9_.-]{3,64}$')
    password: str = Field(min_length=12,max_length=128)
class Item(BaseModel):
    title: str = Field(min_length=1,max_length=120)
    description: str = Field(default='',max_length=8000)
    status: str = Field(default='open',pattern='^(open|active|done)$')
    revision: int = 1

def create_app(path=None):
    store = Store(path or ROOT/'local.sqlite3'); store.initialize()
    with store.transaction() as db:
        db.executescript('''CREATE TABLE IF NOT EXISTS sessions(token TEXT PRIMARY KEY, account INTEGER REFERENCES accounts(id), expires REAL);
        CREATE TABLE IF NOT EXISTS records(id INTEGER PRIMARY KEY, project INTEGER REFERENCES projects(id) ON DELETE CASCADE, module TEXT, title TEXT, description TEXT, status TEXT, revision INTEGER DEFAULT 1);
        CREATE TABLE IF NOT EXISTS activity(id INTEGER PRIMARY KEY, project INTEGER REFERENCES projects(id) ON DELETE CASCADE, action TEXT, created REAL);''')
    app = FastAPI(); hasher = PasswordHasher()
    def actor(db, request):
        token = hashlib.sha256(request.cookies.get('session','').encode()).hexdigest()
        row = db.execute('SELECT account FROM sessions WHERE token=? AND expires>?',(token,time.time())).fetchone()
        if not row: raise HTTPException(401,'Sign in required')
        return row[0]
    @app.middleware('http')
    async def boundary(request, call_next):
        if request.method not in ('GET','HEAD','OPTIONS') and request.headers.get('origin') not in (None,str(request.base_url).rstrip('/')):
            return JSONResponse({'detail':'Invalid origin'},403)
        response=await call_next(request); response.headers['Cache-Control']='no-store'; response.headers['X-Content-Type-Options']='nosniff'; return response
    @app.exception_handler(AccessDenied)
    async def denied(request,exc): return JSONResponse({'detail':'Project unavailable'},403)
    @app.post('/api/signup')
    def signup(data:Credentials):
        with store.transaction() as db:
            if db.execute('SELECT 1 FROM accounts WHERE username=?',(data.username.lower(),)).fetchone(): raise HTTPException(409,'Account exists')
            db.execute('INSERT INTO accounts(username,password_hash) VALUES(?,?)',(data.username.lower(),hasher.hash(data.password)))
        return {'ok':True}
    @app.post('/api/login')
    def login(data:Credentials):
        with store.transaction() as db:
            row=db.execute('SELECT * FROM accounts WHERE username=?',(data.username.lower(),)).fetchone()
            try: valid=row is not None and hasher.verify(row['password_hash'],data.password)
            except VerificationError: valid=False
            if not valid: raise HTTPException(401,'Invalid credentials')
            token=secrets.token_urlsafe(32); db.execute('INSERT INTO sessions VALUES(?,?,?)',(hashlib.sha256(token.encode()).hexdigest(),row['id'],time.time()+3600))
        response=JSONResponse({'ok':True}); response.set_cookie('session',token,httponly=True,samesite='strict',max_age=3600); return response
    @app.post('/api/logout')
    def logout(request:Request):
        with store.transaction() as db: db.execute('DELETE FROM sessions WHERE token=?',(hashlib.sha256(request.cookies.get('session','').encode()).hexdigest(),))
        response=JSONResponse({'ok':True}); response.delete_cookie('session'); return response
    @app.get('/api/projects')
    def projects(request:Request):
        with store.transaction() as db: return [dict(r) for r in db.execute('SELECT * FROM projects WHERE owner=?',(actor(db,request),))]
    @app.post('/api/projects')
    def new_project(data:Item,request:Request):
        with store.transaction() as db:
            uid=actor(db,request)
            if db.execute('SELECT 1 FROM projects WHERE owner=? AND name=?',(uid,data.title)).fetchone(): raise HTTPException(409,'Project exists')
            return {'id':create_project(db,uid,data.title,data.description or 'New project')}
    @app.get('/api/modules')
    def modules(): return MODULES
    def check(module):
        if module not in MODULES: raise HTTPException(404,'Unknown module')
    @app.get('/api/projects/{project}/summary')
    def summary(project:int,request:Request):
        with store.transaction() as db:
            require_owner(db,actor(db,request),project)
            return [dict(r) for r in db.execute('SELECT module,status,count(*) AS total FROM records WHERE project=? GROUP BY module,status',(project,))]
    @app.get('/api/projects/{project}/{module}')
    def records(project:int,module:str,request:Request):
        check(module)
        with store.transaction() as db:
            require_owner(db,actor(db,request),project); return [dict(r) for r in db.execute('SELECT * FROM records WHERE project=? AND module=? ORDER BY id DESC',(project,module))]
    @app.post('/api/projects/{project}/{module}')
    def add(project:int,module:str,data:Item,request:Request):
        check(module)
        with store.transaction() as db:
            require_owner(db,actor(db,request),project); return {'id':db.execute('INSERT INTO records(project,module,title,description,status) VALUES(?,?,?,?,?)',(project,module,data.title,data.description,data.status)).lastrowid}
    @app.put('/api/projects/{project}/{module}/{item}')
    def edit(project:int,module:str,item:int,data:Item,request:Request):
        check(module)
        with store.transaction() as db:
            require_owner(db,actor(db,request),project)
            if not db.execute('UPDATE records SET title=?,description=?,status=?,revision=revision+1 WHERE project=? AND module=? AND id=? AND revision=?',(data.title,data.description,data.status,project,module,item,data.revision)).rowcount: raise HTTPException(409,'Missing or stale record')
        return {'ok':True}
    @app.delete('/api/projects/{project}/{module}/{item}')
    def delete(project:int,module:str,item:int,request:Request):
        check(module)
        with store.transaction() as db:
            require_owner(db,actor(db,request),project); db.execute('DELETE FROM records WHERE project=? AND module=? AND id=?',(project,module,item))
        return {'ok':True}
    @app.get('/')
    def home(): return FileResponse(ROOT/'static/index.html')
    app.mount('/static',StaticFiles(directory=ROOT/'static'),name='static')
    return app
