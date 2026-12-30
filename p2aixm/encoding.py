"""Deterministic, version-pinned compiler; no LLM-generated XML."""
import sys,uuid,zipfile
from pathlib import Path
from .common import ROOT,read_json,sha,dt
try:
    from lxml import etree as E
except ImportError:
    if sys.platform=='win32' and sys.version_info[:2]==(3,12):sys.path.insert(0,str(ROOT/'vendor312'))
    from lxml import etree as E

NS={'a':'http://www.aixm.aero/schema/5.2','m':'http://www.aixm.aero/schema/5.2/message','g':'http://www.opengis.net/gml/3.2','x':'http://www.w3.org/1999/xlink'}
def q(p,n):return '{'+NS[p]+'}'+n
def node(parent,name,value=None,**attrs):
    el=E.SubElement(parent,q('a',name),attrs)
    if value is not None:el.text=str(value)
    return el
def gid(value):return 'id_'+uuid.uuid5(uuid.NAMESPACE_URL,'p2aixm:xml-node:'+value).hex

def compile_xml(objects,plans,events):
    root=E.Element(q('m','AIXMBasicMessage'),nsmap=NS,attrib={q('g','id'):'P2AIXM_Research'})
    E.SubElement(root,q('g','description')).text='Partial historical research dataset. Baselines reflect supplied publication evidence; no facility lifetime or normal operational availability asserted. Not a complete Digital NOTAM event encoding.'
    accepted=[p for p in plans if p['state']=='accepted'];trace=[]
    identity=[p for p in accepted if p['concept'] in ['runway.identity','navaid.identity']]
    identitydates=[p['temporal']['start'] for p in identity]
    if not identitydates:raise ValueError('No supported source identity; cannot compile')
    base_date=min(identitydates,key=dt)
    feature_nodes={}
    def add_slice(feature,typ,interpretation,start,end,sequence,token):
        ts=node(node(feature,'timeSlice'),typ+'TimeSlice',**{q('g','id'):gid(token)})
        period=E.SubElement(E.SubElement(ts,q('g','validTime')),q('g','TimePeriod'),{q('g','id'):gid(token+'period')})
        E.SubElement(period,q('g','beginPosition')).text=start
        endnode=E.SubElement(period,q('g','endPosition'))
        if end:endnode.text=end
        else:endnode.set('indeterminatePosition','unknown')
        node(ts,'interpretation',interpretation);node(ts,'sequenceNumber',sequence);node(ts,'correctionNumber',0)
        return ts
    def tracked(parent,name,value,key,planids,unit=None):
        el=node(parent,name,value,**({'uom':unit} if unit else {}))
        trace.append({'object_key':key,'_node':el,'value':value,'unit':unit,'plan_ids':planids})
        return el
    order={'AirportHeliport':0,'Runway':1,'RunwayDirection':2,'Localizer':3,'Glidepath':3,'DME':3,'MarkerBeacon':3,'Navaid':4}
    for key,o in sorted(objects.items(),key=lambda kv:(order.get(kv[1]['type'],99),kv[0])):
        typ=o['type']
        if typ not in order:continue
        feature=E.SubElement(E.SubElement(root,q('m','hasMember')),q('a',typ),{q('g','id'):'uuid_'+o['uuid']})
        E.SubElement(feature,q('g','identifier'),codeSpace='urn:uuid:').text=o['uuid']
        relevant=[p for p in accepted if p.get('object_key')==key and p['temporal']['kind']=='baseline']
        dates={p['temporal']['start'] for p in relevant}
        if len(dates)>1:raise ValueError('Different baseline dates require explicit temporal assembly, not silent merging')
        start=next(iter(dates)) if dates else base_date
        ts=add_slice(feature,typ,'BASELINE',start,None,1,key+'baseline'+start)
        evidence=[p['plan_id'] for p in identity if p['object_key'].split('|')[0]==o['airport']]
        if typ=='Navaid':tracked(ts,'type',o['navaid_type'],key,evidence)
        if o['designator']:tracked(ts,'designator',o['designator'],key,evidence)
        if typ=='AirportHeliport':tracked(ts,'locationIndicatorICAO',o['airport'],key,evidence)
        if typ=='Runway':tracked(ts,'type','RWY',key,evidence)
        fields={'Runway':['runway.length','runway.width'],'RunwayDirection':['direction.true_bearing']}.get(typ,[])
        for concept in fields:
            ps=[p for p in relevant if p['concept']==concept]
            if ps:tracked(ts,ps[0]['target']['path'],ps[0]['value'],key,[p['plan_id'] for p in ps],ps[0]['unit'])
        if typ=='Navaid':
            for target in o['components']:
                comp=node(node(ts,'navaidEquipment'),'NavaidComponent',**{q('g','id'):gid(key+target)})
                node(comp,'theNavaidEquipment',**{q('x','href'):'#uuid_'+objects[target]['uuid']})
                trace.append({'object_key':key,'_node':comp,'target_object':target,'plan_ids':evidence})
        for relation,target in o['relations'].items():
            el=node(ts,relation,**{q('x','href'):'#uuid_'+objects[target]['uuid']})
            trace.append({'object_key':key,'_node':el,'target_object':target,'plan_ids':evidence})
        feature_nodes[key]=feature
    seq={}
    for event in sorted(events,key=lambda e:(e['object_key'],e['published_start'],e['event_id'])):
        if event['concept'] not in ['runway.status','navaid.status']:raise ValueError('Unsupported event encoder')
        for key in event['target_object_keys']:
            o=objects[key]
            if event['concept']=='runway.status' and o['type']!='RunwayDirection':raise ValueError('Closure target must be RunwayDirection')
            for index,(start,end) in enumerate(event['intervals']):
                seq[key]=seq.get(key,0)+1;token=event['event_id']+key+str(index)
                ts=add_slice(feature_nodes[key],o['type'],'TEMPDELTA',start,end,seq[key],token)
                availability_type='NavaidOperationalStatus' if event['concept']=='navaid.status' else 'ManoeuvringAreaAvailability'
                avail=node(node(ts,'availability'),availability_type,**{q('g','id'):gid(token+'availability')})
                plans_used=event['source_plans']+[w['plan_id'] for w in event['withdrawals']]
                tracked(avail,'operationalStatus',event['value'],key,plans_used)
                trace.append({'object_key':key,'_node':ts,'interval':[start,end],'plan_ids':plans_used,'event_id':event['event_id']})
    # Sibling indices are stable only after all time slices and components exist.
    for row in trace:
        row['xml_node']=root.getroottree().getpath(row.pop('_node'))
    return root,trace

class OfflineResolver(E.Resolver):
    def __init__(self):
        self.base=ROOT/'standards/aixm52';self.catalog=read_json(self.base/'catalog.json')
    def resolve(self,url,pubid,context):
        if url in self.catalog:
            rel=self.catalog[url].replace('schemas/','',1)
            return self.resolve_filename(str(self.base/rel),context)
        if url.startswith(('http:','https:')):raise OSError('Schema dependency not bundled: '+url)
        return None

def official_schema():
    base=ROOT/'standards/aixm52'
    for item in read_json(base/'sources.json'):
        path=base/item['path'].replace('schemas/','',1)
        if sha(path)!=item['sha256']:raise ValueError('Schema hash mismatch: '+str(path))
    with zipfile.ZipFile(base/'aixm_5_2_0_xsd.zip') as archive:
        for name in archive.namelist():
            if name.endswith('.xsd') and (base/'aixm'/name).read_bytes()!=archive.read(name):raise ValueError('AIXM XSD differs from official archive')
    parser=E.XMLParser(no_network=True,resolve_entities=False);parser.resolvers.add(OfflineResolver())
    return E.XMLSchema(E.parse(str(base/'aixm/message/AIXM_BasicMessage.xsd'),parser))

def read_xml_status(root,identifier,at):
    feature=root.find(f"m:hasMember/*[g:identifier='{identifier}']",NS)
    if feature is None:return 'UNKNOWN'
    if E.QName(feature).localname=='Runway':
        ref='#'+feature.get(q('g','id'))
        dirs=root.xpath('//a:RunwayDirection[a:timeSlice/a:RunwayDirectionTimeSlice/a:usedRunway[@x:href=$ref]]',namespaces=NS,ref=ref)
        values=[read_xml_status(root,d.findtext('g:identifier',namespaces=NS),at) for d in dirs]
        return 'CLOSED' if len(values)==2 and all(v=='CLOSED' for v in values) else ('UNKNOWN' if not values or all(v=='UNKNOWN' for v in values) else 'CONFLICT')
    statuses=set()
    for ts in feature.findall('a:timeSlice/*',NS):
        if ts.findtext('a:interpretation',namespaces=NS)!='TEMPDELTA':continue
        a=ts.findtext('g:validTime/g:TimePeriod/g:beginPosition',namespaces=NS)
        b=ts.findtext('g:validTime/g:TimePeriod/g:endPosition',namespaces=NS)
        if a and b and dt(a)<=dt(at)<dt(b):
            statuses.update(ts.xpath('.//a:operationalStatus/text()',namespaces=NS))
    return next(iter(statuses)) if len(statuses)==1 else ('CONFLICT' if statuses else 'UNKNOWN')
