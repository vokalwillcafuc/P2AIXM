import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path

_SOURCE_ROOT = Path(__file__).resolve().parents[1]
ROOT = Path(os.environ.get('P2AIXM_HOME',str(_SOURCE_ROOT if (_SOURCE_ROOT/'config').exists() else Path(__file__).resolve().parent/'resources')))
VERSION = '5.2'

def canonical(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':'))

def digest(x):
    return hashlib.sha256(canonical(x).encode()).hexdigest()

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def now():
    return datetime.now(timezone.utc).isoformat()

def dt(x):
    if not isinstance(x,str):raise ValueError('Missing or non-string timestamp')
    d=datetime.fromisoformat(x.replace('Z','+00:00'))
    return d.replace(tzinfo=timezone.utc) if d.tzinfo is None else d

def write_json(path, data):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))

def ndjson(path):
    return [json.loads(l) for l in Path(path).read_text(encoding='utf-8-sig').splitlines() if l.strip()]

def direction(s):
    import re
    m=re.fullmatch(r'(\d{1,2})([LRC]?)',str(s).strip().upper())
    if not m or not 1<=int(m[1])<=36:raise ValueError('Invalid runway direction')
    return f'{int(m[1]):02}{m[2]}'

def runway(s):
    import re
    return '/'.join(sorted(direction(t) for t in re.split(r'[/\-]',str(s).strip())))
