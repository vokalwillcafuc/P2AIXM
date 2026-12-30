"""Bounded adapters. No original AI extraction model is invoked here."""
import csv
import re
from datetime import datetime,timezone
from pathlib import Path
from .common import read_json,sha,digest

def fragment(source,label,value,hints,unit=None,temporal=None,context=None,method='cached_external_record'):
    body={'source':source,'label':label,'value':value,'unit':unit,'object_hints':hints,
          'temporal':temporal or {},'context':context or {},'extraction_method':method}
    return {'id':'f_'+digest(body)[:24],**body}

def load_records(path,profile):
    path=Path(path)
    if path.suffix.lower()=='.csv':
        with path.open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
    elif path.suffix.lower()=='.jsonl':
        from .common import ndjson
        rows=ndjson(path)
    else:
        x=read_json(path);rows=x[profile['records_key']] if profile.get('records_key') else x
    if profile.get('expand_fields'):
        field_key=profile['expand_fields'];expanded=[]
        for parent_index,parent in enumerate(rows):
            for child in parent.get(field_key,[]):
                expanded.append({**{k:v for k,v in parent.items() if k!=field_key},**child,
                                 '_parent_row':parent_index+1,'_original_group':parent})
        rows=expanded
    out=[]
    for i,row in enumerate(rows):
        def get(key,default=None):
            v=row.get(profile.get(key,key),default)
            return default if v=='' else v
        source=get('source')
        if isinstance(source,str):
            import json
            source=json.loads(source) if source.lstrip().startswith('{') else read_json(path.parent/source)
        source={**(source or {}),'adapter_input':str(path.name),'adapter_row':i+1,'raw_record':row}
        hints=get('object_hints')
        if isinstance(hints,str):
            import json
            hints=json.loads(hints)
        temporal=get('temporal',{})
        if isinstance(temporal,str):
            import json
            temporal=json.loads(temporal)
        context=get('context',{})
        if isinstance(context,str):
            import json
            context=json.loads(context)
        out.append(fragment(source,get('label'),get('value'),hints or {},get('unit'),temporal,context,get('method','cached_external_record')))
    return out

def notam_time(raw):
    if not raw or not re.fullmatch(r'\d{10}',raw.strip()):raise ValueError('Unsupported or uncertain NOTAM time')
    return datetime.strptime(raw.strip(),'%y%m%d%H%M').replace(tzinfo=timezone.utc).isoformat().replace('+00:00','Z')

def parse_notam(row,source):
    text=row['source_text'];header=re.search(r'\b([A-Z]\d{4}/\d{2})\s+NOTAM([NRC])(?:\s+([A-Z]\d{4}/\d{2}))?',text)
    if not header:raise ValueError('Unrecognised NOTAM header')
    fields={m[1]:m[2].strip().rstrip(')').strip() for m in re.finditer(r'([ABCDEFGQ])\)\s*(.*?)(?=\n\s*[ABCDEFGQ]\)|\Z)',text,re.S)}
    airport=fields.get('A','');errors=[]
    if not re.fullmatch(r'[A-Z]{4}',airport):errors.append('ambiguous_airport')
    try:start=notam_time(fields.get('B'))
    except ValueError:start=None;errors.append('missing_or_unsupported_start')
    kind=header[2]
    try:end=notam_time(fields.get('C')) if kind!='C' else None
    except ValueError:end=None;errors.append('missing_or_uncertain_end')
    e=fields.get('E','');match=re.fullmatch(r'(?:[A-Z]{3,4}\s+)?RWY\s+(\d{1,2}[LRC]?[/\-]\d{1,2}[LRC]?)\s+CLSD(?:\s+CANCELED)?',e)
    if not match and kind!='C':errors.append('unsupported_operational_statement')
    schedule=fields.get('D')
    if schedule and not re.fullmatch(r'(?:DAILY\s+)?\d{4}-\d{4}',schedule):errors.append('unsupported_schedule')
    temporal={'kind':'withdrawal' if kind=='C' else 'temporary','start':start,'end':end,
              'notice_id':header[1],'lifecycle':kind,'reference':header[3],'schedule':schedule,
              'interpretation_errors':errors}
    source={**source,'quote':text,'source_record_id':row.get('record_id'),'original_notice':row}
    return fragment(source,'runway status','CLSD',{'airport':airport,'runway':match[1] if match else None},
                    temporal=temporal,method='executed_bounded_regex_on_original_text')
