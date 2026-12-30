"""Single published area profile. Explicit SFC–FL notices with one UTC interval."""
from pathlib import Path
from datetime import datetime
import re
from .common import read_json,write_json,sha,dt,ROOT
from .catalog_flow import execute
from .adapters import fragment
from .encoding import q,gid,node,E,NS

def parse(text):
    fields=dict(re.findall(r'^([A-G])\)[ \t]*(.*?)[ \t]*$',text,re.M))
    if 'D' in fields:raise ValueError('schedule not supported by simple airspace adapter')
    msg=re.match(r'^\((\w\d{4}/\d\d) NOTAMN',text)
    restriction=re.fullmatch(r'\w+\s+AIRSPACE\s+(R\d+[A-Z]?) ACT SFC-(FL\d+)',fields['E'])
    if not msg or not restriction or fields.get('F')!='SFC' or fields.get('G')!=restriction[2]:
        raise ValueError('vertical limits absent or inconsistent')
    def instant(k):return datetime.strptime(fields[k],'%y%m%d%H%M').isoformat()+'Z'
    return dict(scope=fields['A'],designator=restriction[1],upper=restriction[2][2:],notice=msg[1],start=instant('B'),end=instant('C'))

def run(d,out,condition='full'):
    b=read_json(d/'baseline.json');origin=read_json(d/'origin.json')
    if sha(ROOT/b['source']['path'])!=b['source']['sha256'] or sha(d/'notice.txt')!=origin['excerpt_sha256']:raise ValueError('source hash mismatch')
    reg=[];fs=[];review=[]
    def source(path):
        return dict(path=path.relative_to(ROOT).as_posix(),sha256=sha(path))
    key=b['scope']+'|Airspace|'+b['designator']
    if condition!='without_baseline':
        reg=[dict(key=key,type='Airspace',scope=b['scope'],aliases=[b['designator']],valid_from=b['start'],confirmed=True,source=b['source'])]
        def add(field,label,unit=None):
            s=dict(**source(d/'baseline.json'),kind='structured_json',locator='/'+field,unit_locator='/upper_unit' if unit else None,origin=b['source'])
            fs.append(fragment(s,label,b[field],dict(reference_key=key,type='Airspace'),unit,dict(kind='baseline',start=b['start']),context={'crs':b['crs']},method=b['method']))
        for k in ('type','designator','name'):add(k,'Airspace '+k)
        volume='Airspace.geometryComponent.AirspaceGeometryComponent.theAirspaceVolume.AirspaceVolume.'
        add('upper',volume+'upperLimit',b['upper_unit']);add('upper_reference',volume+'upperLimitReference')
        add('lower',volume+'lowerLimit');add('polygon','Published area boundary')
        if condition=='conflicting_reference':
            reg.append(dict(reg[0],aliases=['CONFLICT']))
    if condition!='without_notice':
        text=(d/'notice.txt').read_text(encoding='ascii')
        try:
            n=parse(text.replace('F) SFC','') if condition=='without_levels' else text.replace('B) ','') if condition=='without_time' else text)
            t=dict(kind='temporary',lifecycle='N',notice_id=n['notice'],start=n['start'],end=n['end'])
            s=dict(**source(d/'notice.txt'),kind='source_text',start=0,end=len(text),quote=text,origin=origin)
            fs.append(fragment(s,'Airspace temporary status','ACT',dict(scope=n['scope'],alias=n['designator'],type='Airspace'),temporal=t,context={'layer':n},method='bounded regex'))
        except (KeyError,ValueError) as e:review.append(dict(reason=str(e),source=origin))
    report=execute(reg,fs,out)
    write_json(out/'intake_review.json',review)
    return report

def checked_ring(points):
    if not isinstance(points,list) or len(points)<4 or points[0]!=points[-1]:raise ValueError('ring_not_closed')
    if not all(-90<=a<=90 and -180<=b<=180 for a,b in points):raise ValueError('ring_invalid_coordinate')
    area=sum(x[1]*y[0]-y[1]*x[0] for x,y in zip(points,points[1:]))
    if abs(area)<1e-10:raise ValueError('degenerate_ring')
    return list(reversed(points)) if area<0 else points

def polygon(leaf,points,token):
    surface=node(leaf,'Surface',**{q('g','id'):gid(token+'polygon'),'srsName':'urn:ogc:def:crs:EPSG::4269'})
    x=surface
    for name in ('patches','PolygonPatch','exterior','LinearRing','posList'):x=E.SubElement(x,q('g',name))
    x.set('srsDimension','2');x.text=' '.join(str(z) for pair in points for z in pair)

def layer(parent,n,token):
    area=node(node(parent,'levels'),'AirspaceLayer',**{q('g','id'):gid(token+'layer')})
    node(area,'upperLimit',n['upper'],uom='FL')
    node(area,'upperLimitReference','STD')
    node(area,'lowerLimit','GND')
    return area

