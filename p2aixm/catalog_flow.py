"""Shared bounded fact-to-feature flow for explicit reference identities.

The registry is supplied evidence, never inferred from evaluation answers. This
module performs no extraction from raw images and no unconstrained XML generation.
"""
from collections import defaultdict
from .decisions import active_events,annotate,resolve
from decimal import Decimal,InvalidOperation
from pathlib import Path
import json,uuid,sqlite3,re
from .common import ROOT,read_json,write_json,digest,dt,now,sha
from .store import Store
from .adapters import load_records
from .engine import intervals,build_events
from .encoding import E,NS,q,node,gid,official_schema

LENGTH={'M':Decimal('1'),'FT':Decimal('0.3048'),'KM':Decimal('1000'),'NM':Decimal('1852')}
FREQ={'HZ':Decimal('1'),'KHZ':Decimal('1000'),'MHZ':Decimal('1000000')}

def number(value,unit,entry):
    if entry['data_type']=='ValDistanceVerticalType' and value in ('GND','UNL') and not unit:
        if (value=='GND' and entry['path'].endswith('/lowerLimit')) or (value=='UNL' and entry['path'].endswith('/upperLimit')):
            return value,None
        raise ValueError('unsupported_vertical_special_value')
    try:n=Decimal(str(value))
    except InvalidOperation:raise ValueError('invalid_number')
    if not n.is_finite() or n<0:raise ValueError('invalid_number')
    if entry['units']:
        if not unit:raise ValueError('missing_unit')
        unit=str(unit).upper()
        if unit not in entry['units']:raise ValueError('unsupported_unit')
        # Vertical distances retain reference-sensitive units, including FL.
        if entry['data_type']=='ValDistanceType':n*=LENGTH[unit];unit='M'
        elif entry['data_type']=='ValFrequencyType':n*=FREQ[unit];unit='HZ'
    if 'Bearing' in entry['data_type'] and n>360:raise ValueError('bearing_out_of_range')
    return format(n.normalize(),'f'),unit

class CatalogMapper:
    def __init__(self,store,catalog=None):
        self.store=store;self.catalog=catalog or read_json(ROOT/'config/feature_catalog.json')
        if self.catalog['version']!='5.2':raise ValueError('Version mismatch')
        self.entries=self.catalog['entries']
        self.blocked=set()

    def register(self,records):
        problems=[];groups=defaultdict(list)
        for record in records:groups[record.get('key')].append(record)
        known_types={e['target_type'] for e in self.entries}
        for key,rows in sorted(groups.items(),key=lambda p:str(p[0])):
            if len({digest(r) for r in rows})>1:
                self.blocked.add(key);problems.append({'object_key':key,'issues':['conflicting_registry_records']});continue
            r=rows[0]
            if not key or r.get('type') not in known_types or not r.get('source') or not r.get('confirmed'):
                self.blocked.add(key);problems.append({'object_key':key,'issues':['unconfirmed_registry_record']});continue
            try:
                dt(r['valid_from'])
                if r.get('valid_to') and dt(r['valid_to'])<=dt(r['valid_from']):raise ValueError()
                uid=r.get('identifier')
                if uid and uuid.UUID(uid).version!=4:raise ValueError()
            except (KeyError,ValueError,TypeError):
                self.blocked.add(key);problems.append({'object_key':key,'issues':['invalid_reference_time_or_identifier']});continue
            details={k:r.get(k) for k in ['scope','aliases','valid_from','valid_to','source','identifier']}
            try:self.store.feature(key,r['type'],details,identifier=uid)
            except (ValueError,sqlite3.IntegrityError) as exc:
                self.blocked.add(key);problems.append({'object_key':key,'issues':['registry_conflict'],'details':str(exc)})
        return problems

    def retrieve(self,label,typ=None):
        label=str(label or '').strip().casefold()
        return [e for e in self.entries if (typ is None or e['target_type']==typ)
                and label in [e['concept'].casefold()]+[a.casefold() for a in e['aliases']]]

    def map(self,fragments):
        objects=self.store.objects();plans=[]
        for f in fragments:
            h=f['object_hints'];key=h.get('reference_key');o=objects.get(key)
            candidates=resolve(objects,h,self.blocked)
            typ=objects[candidates[0]]['type'] if len(candidates)==1 else h.get('type')
            choices=self.retrieve(f['label'],typ)
            e=choices[0] if len(choices)==1 else None
            p={'plan_id':'p_'+f['id'],'fragment_id':f['id'],'source':f['source'],
               'raw_value':f['value'],'value':f['value'],'unit':f.get('unit'),
               'temporal':f.get('temporal',{}),'recorded_at':f.get('recorded_at'),
               'object_candidates':candidates,'retrieved_candidates':[x['concept'] for x in choices],
               'concept':e['concept'] if e else None,'target':None,'state':'pending','issues':[],
               'mapping_method':'deterministic_catalog','extraction_method':f['extraction_method']}
            if not e:p['issues'].append('mapping_not_unique_or_unsupported')
            else:p['target']={k:e[k] for k in ['target_type','path','version','rule','official_basis']}
            if len(candidates)!=1:p['issues'].append('object_not_uniquely_identified')
            else:p['object_key']=candidates[0]
            if not f.get('source'):p['issues'].append('missing_source')
            p['issues'].extend(f.get('context',{}).get('source_errors',[]))
            if f.get('context',{}).get('repeated_path'):p['issues'].append('repeated_structure_not_supported')
            p['occurrence']=f.get('context',{}).get('occurrence',1)
            if not isinstance(p['occurrence'],int) or p['occurrence']<1:p['issues'].append('invalid_ordinal')
            nil=f.get('context',{}).get('nil_reason')
            if nil is not None:
                p['nil_reason']=nil
                if not e or e['concept'] not in self.catalog.get('nil_profile',[]) or nil not in ('unknown','inapplicable','unspecified') or f['value'] is not None or f.get('unit'):
                    p['issues'].append('unsupported_nil_or_conflicting_value')
            elif f['value'] is None and f.get('temporal',{}).get('kind')!='withdrawal':p['issues'].append('missing_value')
            if e and f['value'] is not None and f.get('temporal',{}).get('kind')!='withdrawal':
                try:
                    if f['source'].get('source_version')=='5.1.1':
                        code=str(f['value'])
                        if e['concept']=='Airspace.type' and code in ('HTZ','OTHER:TIA','OTHER:TIZ','OTHER:MOA'):
                            p['value']='MOA' if code=='OTHER:MOA' else 'FIZ'
                            if p['value']=='FIZ':p['local_type']=code.removeprefix('OTHER:')
                            p['conversion']='AIXM-574'
                        if e['data_type']=='CodeVerticalStructureType' and code=='NATURAL_HIGHPOINT':
                            p['value']='TERRAIN_HIGHPOINT';p['conversion']='AIXM-577'
                    if e['kind']=='nad83_ring':
                        from .area import checked_ring
                        if f['context'].get('crs')!='urn:ogc:def:crs:EPSG::4269':raise ValueError('unsupported_crs')
                        p['value']=checked_ring(f['value'])
                    if e['concept']=='Airspace.temporary_status' and f['context'].get('layer'):
                        p['layer']=f['context']['layer']
                        if f['value']!='ACT' or not str(p['layer']['upper']).isdigit():raise ValueError('unsupported_layer')
                        p['value']='ACTIVE'
                    if e['kind']=='number':p['value'],p['unit']=number(f['value'],f.get('unit'),e)
                    elif e['kind']=='enum' and str(p['value']) not in e['values']:
                        if e['data_type'] not in ('CodeVerticalStructureType','CodeAirspaceType','CodeDesignatedPointType') or not re.fullmatch(r'OTHER(:[A-Z0-9_]{1,58})?',str(f['value'])):
                            raise ValueError('invalid_code')
                    elif e['kind']=='reference':
                        target=str(f['value']);p['reference_target']=target
                        if target not in objects or target in self.blocked:raise ValueError('unresolved_reference')
                        if objects[target]['type'] not in e['target_types']:raise ValueError('reference_type_mismatch')
                except ValueError as exc:p['issues'].append(str(exc))
            t=p['temporal'];kind=t.get('kind')
            if not e or kind not in e['temporal_kinds']:p['issues'].append('unsupported_temporal_kind')
            else:
                try:
                    dt(t['start'])
                    if kind=='temporary':
                        if not t.get('end') or dt(t['end'])<=dt(t['start']):raise ValueError()
                        if 'T' not in t['start'] or 'T' not in t['end']:raise ValueError()
                        if not all(z.endswith('Z') or '+' in z[10:] for z in [t['start'],t['end']]):raise ValueError()
                        if len(candidates)==1:
                            ref=objects[candidates[0]]
                            if dt(t['start'])<dt(ref['valid_from']) or (ref.get('valid_to') and dt(t['end'])>dt(ref['valid_to'])):p['issues'].append('outside_baseline_validity')
                        intervals(t)
                    if kind=='baseline' and len(candidates)==1:
                        ref=objects[candidates[0]]
                        if t['start']!=ref['valid_from'] or t.get('end')!=ref.get('valid_to'):p['issues'].append('baseline_edition_mismatch')
                except (ValueError,KeyError,TypeError):p['issues'].append('invalid_time_or_schedule')
            if kind=='withdrawal' and not t.get('reference'):p['issues'].append('missing_lifecycle_reference')
            if not p['issues']:p['state']='lifecycle' if kind=='withdrawal' else 'accepted'
            plans.append(p)
        groups=defaultdict(list)
        for p in plans:
            if p['state']=='accepted' and p['temporal']['kind']=='baseline':groups[(p['object_key'],p['concept'],p['occurrence'])].append(p)
        for group in groups.values():
            if len({(str(p['value']),p['unit'],p.get('nil_reason')) for p in group})>1:
                for p in group:p['state']='pending';p['issues'].append('conflicting_source_values')
        return plans

def compile_catalog(objects,plans,events):
    accepted=[p for p in plans if p['state']=='accepted'];by_object=defaultdict(list)
    for p in accepted:
        if p['temporal']['kind']=='baseline':by_object[p['object_key']].append(p)
    # A relation cannot cause an empty target feature to be invented.
    changed=True
    while changed:
        changed=False
        for key,rows in list(by_object.items()):
            for p in list(rows):
                if p.get('reference_target') and p['reference_target'] not in by_object:
                    p['state']='pending';p['issues'].append('target_has_no_confirmed_baseline_facts');rows.remove(p);changed=True
            if not rows:del by_object[key];changed=True
    root=E.Element(q('m','AIXMBasicMessage'),nsmap=NS,attrib={q('g','id'):'P2AIXM_v03'})
    E.SubElement(root,q('g','description')).text='Bounded research projection, not a complete operational or Digital NOTAM data set.'
    trace=[];features={};orders=read_json(ROOT/'config/schema_order.json')
    def slice_for(feature,typ,kind,start,end,token,sequence):
        ts=node(node(feature,'timeSlice'),typ+'TimeSlice',**{q('g','id'):gid(token)})
        period=E.SubElement(E.SubElement(ts,q('g','validTime')),q('g','TimePeriod'),{q('g','id'):gid(token+'valid')})
        E.SubElement(period,q('g','beginPosition')).text=start
        ep=E.SubElement(period,q('g','endPosition'))
        if end:ep.text=end
        else:ep.set('indeterminatePosition','unknown')
        node(ts,'interpretation',kind);node(ts,'sequenceNumber',sequence);node(ts,'correctionNumber',0)
        return ts
    def put(ts,p,ids):
        parent=ts
        parts=p['target']['path'].split('/')
        for idx,part in enumerate(parts[:-1]):
            ordinal=p.get('occurrence',1) if idx==0 else 1
            matches=parent.findall(q('a',part))
            child=matches[ordinal-1] if len(matches)>=ordinal else None
            if child is None:
                child=node(parent,part)
                if part[0].isupper():child.set(q('g','id'),gid(ts.get(q('g','id'))+'/'.join(parts[:idx+1])+':'+str(p.get('occurrence',1))))
            parent=child
        leaf=node(parent,parts[-1])
        if p['concept']=='Airspace.horizontal_projection':
            from .area import polygon
            polygon(leaf,p['value'],p['plan_id'])
        elif p.get('nil_reason'):
            leaf.set('{http://www.w3.org/2001/XMLSchema-instance}nil','true')
            if p['nil_reason']!='unspecified':leaf.set('nilReason',p['nil_reason'])
        elif p.get('reference_target'):leaf.set(q('x','href'),'#uuid_'+objects[p['reference_target']]['uuid'])
        else:
            leaf.text=str(p['value'])
            if p['unit']:leaf.set('uom',p['unit'])
        if p.get('layer'):
            from .area import layer
            a=layer(parent,p['layer'],ts.get(q('g','id')))
            trace.append(dict(object_key=p['object_key'],path='activation/AirspaceActivation/levels',plan_ids=ids,_node=a,value=p['layer']))
        if p.get('local_type'):
            local=node(ts,'localType',p['local_type'])
            trace.append(dict(object_key=p['object_key'],path='localType',plan_ids=ids,_node=local,value=p['local_type']))
        trace.append({'object_key':p['object_key'],'path':p['target']['path'],'plan_ids':ids,
                      'xml_node':None,'_node':leaf,'value':p['value'],'unit':p['unit']})
    for key,rows in sorted(by_object.items()):
        obj=objects[key];typ=obj['type']
        feature=E.SubElement(E.SubElement(root,q('m','hasMember')),q('a',typ),{q('g','id'):'uuid_'+obj['uuid']})
        E.SubElement(feature,q('g','identifier'),codeSpace='urn:uuid:').text=obj['uuid']
        ts=slice_for(feature,typ,'BASELINE',obj['valid_from'],obj.get('valid_to'),key+'baseline',1)
        concepts=defaultdict(list)
        for p in rows:concepts[(p.get('occurrence',1),p['concept'])].append(p)
        for _,group in sorted(concepts.items()):put(ts,group[0],[p['plan_id'] for p in group])
        features[key]=feature
    plans_by_id={p['plan_id']:p for p in plans};seq=defaultdict(int)
    for event in sorted(events,key=lambda e:e['event_id']):
        key=event['object_key']
        if key not in features:
            for pid in event['source_plans']:
                p=plans_by_id[pid];p['state']='pending';p['issues'].append('event_without_encoded_baseline')
            continue
        p=plans_by_id[event['source_plans'][0]]
        for i,(start,end) in enumerate(event['intervals']):
            seq[key]+=1;ts=slice_for(features[key],objects[key]['type'],'TEMPDELTA',start,end,event['event_id']+str(i),seq[key])
            put(ts,p,event['source_plans']+[w['plan_id'] for w in event['withdrawals']])
            trace.append({'object_key':key,'path':'validTime','plan_ids':event['source_plans']+[w['plan_id'] for w in event['withdrawals']],
                          'xml_node':None,'_node':ts,'interval':[start,end]})
    for el in root.iter():
        typ=E.QName(el).localname
        if typ.endswith('TimeSlice'):typ=typ[:-9]
        if typ not in orders:continue
        special={'validTime':-4,'interpretation':-3,'sequenceNumber':-2,'correctionNumber':-1}
        rank={name:i for i,name in enumerate(orders[typ])}
        el[:]=sorted(el,key=lambda c:special.get(E.QName(c).localname,rank.get(E.QName(c).localname,999)))
    for t in trace:t['xml_node']=root.getroottree().getpath(t.pop('_node'))
    return root,trace

def validate_catalog(root,objects,plans):
    schema=official_schema();ok=schema.validate(root)
    checks=[{'id':'XSD-5.2','passed':ok,'errors':[str(x) for x in schema.error_log]}]
    ids=[e.get(q('g','id')) for e in root.iter() if e.get(q('g','id'))];targets=set(ids)
    checks.append({'id':'unique_xml_ids','passed':len(ids)==len(targets)})
    refs=[e.get(q('x','href')) for e in root.iter() if e.get(q('x','href'))]
    checks.append({'id':'local_references','passed':all(r.startswith('#') and r[1:] in targets for r in refs)})
    checks.append({'id':'no_unprovided_lifetime','passed':not root.xpath('//a:featureLifetime',namespaces=NS)})
    checks.append({'id':'persistent_feature_identifiers','passed':all(uuid.UUID(v).version==4 for v in root.xpath('//g:identifier/text()',namespaces=NS))})
    return {'executed':checks,'not_checked':['Complete business and national rules','Full Digital NOTAM scenario conformance',
     'Geometry/topology correctness','Operational truth','Complete BASELINE/PERMDELTA/correction lifecycle']}

def query_catalog(objects,plans,events,key,at):
    instant=dt(at);values={}
    for p in plans:
        if p['state']!='accepted' or p.get('object_key')!=key or p['temporal']['kind']!='baseline':continue
        t=p['temporal']
        if dt(t['start'])<=instant and (not t.get('end') or instant<dt(t['end'])):values[p['concept']]={'value':p['value'],'unit':p['unit']}
    active=active_events(objects,events,key,instant)
    statuses={e['value'] for e in active}
    return {'object_key':key,'at':at,'attributes':values,'status':next(iter(statuses)) if len(statuses)==1 else 'CONFLICT' if statuses else 'UNKNOWN',
            'active_events':[e['event_id'] for e in active],'scope':'selected_evidence_only'}

def execute(registry,fragments,output,requests=(),as_of=None):
    output=Path(output);output.mkdir(parents=True,exist_ok=True);store=Store(output/'registry.sqlite')
    try:
        source_checks=verify_sources(fragments)
        errors={c['fragment_id']:c['errors'] for c in source_checks}
        mapper=CatalogMapper(store);review=mapper.register(registry)
        inserted=sum(store.ingest(f) for f in fragments)
        active={f['id'] for f in fragments}
        fs=[f for f in store.fragments(as_of) if f['id'] in active]
        fs=[dict(f,context={**f.get('context',{}),'source_errors':errors[f['id']]}) for f in fs]
        plans=mapper.map(fs);events,life_review=build_events(plans)
        objects=store.objects();root,trace=compile_catalog(objects,plans,events)
        events=[e for e in events if all(next(p for p in plans if p['plan_id']==pid)['state']=='accepted' for pid in e['source_plans'])]
        validation=validate_catalog(root,objects,plans)
        annotate(plans,fs,trace)
        pending=[p for p in plans if p['state']=='pending']+review+life_review
        encoded=len(root.findall('m:hasMember',NS));passed=all(c['passed'] for c in validation['executed'])
        # Failed serialization is retained for diagnosis, not advertised as accepted XML.
        xmlname='aixm.xml' if passed and encoded else 'candidate.invalid.xml'
        if not (passed and encoded) and (output/'aixm.xml').is_file():
            (output/'aixm.xml').rename(output/('prior-'+uuid.uuid4().hex+'.xml'))
        (output/xmlname).write_bytes(E.tostring(root,encoding='UTF-8',xml_declaration=True,pretty_print=True))
        queries=[query_catalog(objects,plans,events,r['object_key'],r['at']) for r in requests]
        report={'version':'5.2','input_fragments':len(fragments),'distinct_fragments':len(fs),'new_fragments':inserted,
          'registered_objects':len(objects),'encoded_objects':encoded,'accepted_plans':sum(p['state']=='accepted' for p in plans),
          'pending_items':len(pending),'events':len(events),'model_calls':0,'validation':validation,'source_checks':source_checks,
          'generated_xml':bool(passed and encoded),'all_executed_checks_passed':passed,'recorded_at':now()}
        for n,v in [('fragments',fs),('objects',objects),('mapping_plans',plans),('events',events),('pending',pending),('provenance',trace),('queries',queries),('report',report)]:write_json(output/(n+'.json'),v)
        return report
    finally:store.close()

def verify_sources(fragments):
    cache={};results=[]
    ns={'a':'http://www.aixm.aero/schema/5.1.1','g':NS['g'],'x':NS['x']}
    for f in fragments:
        s=f.get('source',{});errors=[]
        if s.get('kind')=='synthetic_test':
            results.append({'fragment_id':f['id'],'errors':[],'mode':'synthetic_not_external_truth'});continue
        p=(ROOT/s.get('path','')).resolve()
        if not p.is_relative_to(ROOT.resolve()) or not p.is_file():errors.append('missing_or_external_source')
        else:
            if s.get('kind') in ('structured_json','structured_csv','source_text'):
                errors.extend(verify_structured_source(p,s,f))
                results.append({'fragment_id':f['id'],'errors':errors,'mode':'file_hash_and_declared_locator'});continue
            if p not in cache:
                try:cache[p]=(sha(p),E.parse(str(p),E.XMLParser(resolve_entities=False,no_network=True)))
                except (E.XMLSyntaxError,OSError):
                    results.append({'fragment_id':f['id'],'errors':['unreadable_or_unsupported_source'],'mode':'file_hash_and_xpath'});continue
            checksum,tree=cache[p]
            if checksum!=s.get('sha256'):errors.append('source_hash_mismatch')
            try:
                nodes=tree.xpath(s.get('locator',''),namespaces=ns)
                if len(nodes)!=1:raise ValueError()
                el=nodes[0];value=el.get(q('x','href')) if s.get('quote_attribute')=='href' else el.text
                if value!=s.get('quote') or (str(value) if value is not None else None)!=(str(f['value']) if f['value'] is not None else None):errors.append('source_value_mismatch')
                if (el.get('{http://www.w3.org/2001/XMLSchema-instance}nil') in ('true','1')) != bool(f.get('context',{}).get('nil_reason')) or (el.get('nilReason') or 'unspecified')!=(f.get('context',{}).get('nil_reason') or 'unspecified'):errors.append('source_nil_mismatch')
                if el.get('uom')!=(f.get('unit') or None):errors.append('source_unit_mismatch')
            except (E.XPathError,ValueError,AttributeError):errors.append('source_locator_invalid')
        results.append({'fragment_id':f['id'],'errors':errors,'mode':'file_hash_and_xpath'})
    return results

def verify_structured_source(path,source,fragment):
    """Check declared source positions, without claiming their operational truth."""
    import csv,json
    errors=[]
    if sha(path)!=source.get('sha256'):errors.append('source_hash_mismatch')
    def pointer(data,location):
        if not location.startswith('/'):raise ValueError('JSON pointer required')
        for token in location[1:].split('/'):
            token=token.replace('~1','/').replace('~0','~')
            data=data[int(token)] if isinstance(data,list) else data[token]
        return data
    try:
        kind=source['kind'];text=path.read_text(encoding='utf-8-sig')
        if kind=='structured_json':
            data=json.loads(text);value=pointer(data,source['locator'])
            unit=pointer(data,source['unit_locator']) if source.get('unit_locator') else None
        elif kind=='structured_csv':
            rows=list(csv.DictReader(text.splitlines()));row=rows[int(source['row'])]
            value=row[source['field']];unit=row.get(source.get('unit_field')) or None
        else:
            start=int(source['start']);end=int(source['end']);quote=text[start:end]
            if start<0 or end<=start or quote!=source['quote']:raise ValueError('Source text span mismatch')
            if str(fragment['value']) not in quote:errors.append('source_value_mismatch')
            if fragment.get('unit') and fragment['unit'] not in quote:errors.append('source_unit_mismatch')
            return errors
        if str(value)!=str(fragment['value']):errors.append('source_value_mismatch')
        if (unit or None)!=(fragment.get('unit') or None):errors.append('source_unit_mismatch')
    except (ValueError,KeyError,IndexError,TypeError,OSError):errors.append('source_locator_invalid')
    return errors

def run_manifest(path,output):
    path=Path(path);m=read_json(path);base=path.parent;fs=[]
    if m.get('target_version')!='5.2':raise ValueError('Explicit target_version 5.2 required')
    for item in m['inputs']:fs.extend(load_records(base/item['path'],item.get('profile',{})))
    return execute(read_json(base/m['registry']),fs,output,m.get('queries',[]))
