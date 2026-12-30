import json
import sqlite3
import uuid
from pathlib import Path
from .common import canonical,digest,now

class Store:
    """Append-only source assertions; persistent UUID4 feature registry."""
    def __init__(self,path):
        self.path=Path(path);self.path.parent.mkdir(parents=True,exist_ok=True)
        self.db=sqlite3.connect(self.path)
        self.db.executescript('''
        CREATE TABLE IF NOT EXISTS fragments(id TEXT PRIMARY KEY, hash TEXT NOT NULL, body TEXT NOT NULL, recorded_at TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS objects(key TEXT PRIMARY KEY, uuid TEXT UNIQUE NOT NULL, type TEXT NOT NULL, body TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS executions(id TEXT PRIMARY KEY, recorded_at TEXT NOT NULL, report TEXT NOT NULL);
        ''')

    def ingest(self,f):
        h=digest(f);existing=self.db.execute('SELECT hash FROM fragments WHERE id=?',(f['id'],)).fetchone()
        if existing:
            if existing[0]!=h:raise ValueError('Source fragment ID reused with different content: '+f['id'])
            return False
        self.db.execute('INSERT INTO fragments VALUES(?,?,?,?)',(f['id'],h,canonical(f),now()));self.db.commit();return True

    def fragments(self,as_of=None):
        rows=self.db.execute('SELECT body,recorded_at FROM fragments ORDER BY id')
        from .common import dt
        return [{**json.loads(b),'recorded_at':r} for b,r in rows if as_of is None or dt(r)<=dt(as_of)]

    def feature(self,key,typ,details,identifier=None):
        row=self.db.execute('SELECT uuid,type,body FROM objects WHERE key=?',(key,)).fetchone()
        if row:
            if row[1]!=typ or json.loads(row[2])!=details:raise ValueError('Conflicting feature definition: '+key)
            return row[0]
        identifier=identifier or str(uuid.uuid4())
        if uuid.UUID(identifier).version!=4:raise ValueError('Expected UUID4 identifier')
        self.db.execute('INSERT INTO objects VALUES(?,?,?,?)',(key,identifier,typ,canonical(details)));self.db.commit();return identifier

    def objects(self):
        return {k:{'key':k,'uuid':u,'type':t,**json.loads(b)} for k,u,t,b in self.db.execute('SELECT key,uuid,type,body FROM objects ORDER BY key')}

    def close(self):self.db.close()
