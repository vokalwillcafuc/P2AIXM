import re
from collections import defaultdict
from .decisions import active_events,annotate,resolve
from datetime import timedelta
from .common import read_json,ROOT,direction,runway,dt,digest

class Mapper:
    def __init__(self,store,catalog=None,proposals=None):
        self.store=store;self.catalog=catalog or read_json(ROOT/'config/mappings.json')
        if self.catalog['version']!='5.2':raise ValueError('Only AIXM 5.2 implemented')
        self.proposals=proposals or {};self.entries=self.catalog['entries']

    def retrieve(self,label):
        label=str(label or '').strip().lower()
        tokens=set(re.findall(r'\w+',label))
        ranked=[]
        for e in self.entries:
            exact=label in [a.lower() for a in e['aliases']]+[e['concept']]
            words=set(re.findall(r'\w+',(' '.join(e['aliases'])+' '+e['description']).lower()))
            score=1.0 if exact else len(tokens&words)/max(1,len(tokens))*.7
            ranked.append({'concept':e['concept'],'score':score,'exact':exact,'definition':e['description'],'path':e['path'],'rule':e['rule']})
        return sorted(ranked,key=lambda r:(-r['score'],r['concept']))[:4]

    def register(self,fragments):
        for f in fragments:
            candidates=self.retrieve(f['label'])
            if candidates[0]['concept']!='runway.identity' or not candidates[0]['exact']:continue
            h=f['object_hints'];ad=h.get('airport')
            if not re.fullmatch('[A-Z]{4}',ad or ''):continue
            try:pair=runway(f['value'])
            except ValueError:continue
            if len(pair.split('/'))!=2:continue
            a,b=pair.split('/');opp={'L':'R','R':'L','C':'C','':''}
            if (int(a[:2])+18-1)%36+1!=int(b[:2]) or opp[a[2:]]!=b[2:]:continue
            ak=f'{ad}|AirportHeliport|{ad}';rk=f'{ad}|Runway|{pair}'
            self.store.feature(ak,'AirportHeliport',{'airport':ad,'designator':ad,'relations':{}})
            self.store.feature(rk,'Runway',{'airport':ad,'designator':pair,'relations':{'associatedAirportHeliport':ak}})
            for d in pair.split('/'):
                self.store.feature(f'{ad}|RunwayDirection|{d}','RunwayDirection',{'airport':ad,'designator':d,'relations':{'usedRunway':rk}})
        self.ambiguous=set()
        definitions=defaultdict(set)
        for f in fragments:
            if f['label'].lower()=='ils identification' and f.get('temporal',{}).get('kind')=='baseline':
                h=f['object_hints']
                if not h.get("direction"):continue
                try:d=direction(h['direction'])
                except ValueError:continue
                definitions[(h.get("airport"),d)].add((str(f['value']).replace('-',''),tuple(sorted(f.get("context",{}).get("components",[])))))
        self.ambiguous={pair for pair,values in definitions.items() if len(values)>1}
        # Service/component identity is accepted only from an explicit baseline record.
        for f in fragments:
            if f['label'].lower()!='ils identification' or f.get('temporal',{}).get('kind')!='baseline':continue
            h=f['object_hints'];ad=h.get('airport');d=h.get('direction');ctx=f.get('context',{})
            if not d or not ad:continue
            try:d=direction(d)
            except ValueError:continue
            if (ad,d) in self.ambiguous:continue
            dk=f'{ad}|RunwayDirection|{d}'
            if dk not in self.store.objects():continue
            components=ctx.get('components',[])
            if not {'Localizer','Glidepath'}.issubset(components) or not set(components)<={'Localizer','Glidepath','DME','MarkerBeacon'}:continue
            equipment=[]
            for typ in sorted(components):
                key=f'{ad}|{typ}|ILS-{d}'
                self.store.feature(key,typ,{'airport':ad,'designator':None,'relations':{}});equipment.append(key)
            self.store.feature(f'{ad}|Navaid|ILS-{d}','Navaid',{'airport':ad,'designator':str(f['value']).replace('-',''),
              'navaid_type':'ILS_DME' if 'DME' in components else 'ILS','components':equipment,
              'relations':{'runwayDirection':dk,'servedAirport':f'{ad}|AirportHeliport|{ad}'}})

    def resolve(self,f,entry):
        h=f['object_hints'];ad=h.get('airport');objects=self.store.objects()
        if not ad:return [],'missing_airport'
        pair=h.get('runway');d=h.get('direction')
        try:
            if pair:pair=runway(pair)
            if d:d=direction(d)
            if entry['concept']=='runway.identity':pair=runway(f['value'])
        except ValueError:return [],'invalid_designator'
        typ=entry.get('source_owner_type',entry['target_type'])
        if typ=='Navaid':
            if (ad,d) in self.ambiguous:return [],'navaid_identity_conflict'
            return [k for k,o in objects.items() if o['type']=='Navaid' and o['airport']==ad and o['relations'].get('runwayDirection')==f'{ad}|RunwayDirection|{d}'],'navaid_identity_unconfirmed'
        if typ=='Airspace':
            return [],'published_airspace_baseline_unavailable'
        if typ=='RunwayCentrelinePoint':
            key=f.get('context',{}).get('reference_point_key')
            return ([key] if key in objects else []),'reference_point_unconfirmed'
        matches=[]
        for k,o in objects.items():
            if o['airport']!=ad or o['type']!=typ:continue
            if typ=='Runway':
                if pair and o['designator']==pair:matches.append(k)
                elif not pair and d and d in o['designator'].split('/'):matches.append(k)
            elif typ=='RunwayDirection' and d and o['designator']==d:matches.append(k)
        return matches,'object_not_uniquely_identified'

    def map(self,fragments):
        self.register(fragments);plans=[]
        for f in fragments:
            temporal=f.get('temporal',{});retrieved=self.retrieve(f['label'])
            exact=[r for r in retrieved if r['exact']]
            selected=exact[0]['concept'] if len(exact)==1 else None
            method='deterministic_alias'
            proposal=self.proposals.get(f['id'])
            if selected is None and proposal and proposal.get('selected_concept') in {r['concept'] for r in retrieved}:
                selected=proposal['selected_concept'];method=proposal.get('mode','unverified_proposal')
                if method not in ['actual_local_model','human_confirmed']:selected=None
                if method=='actual_local_model':
                    receipt_path=(ROOT/proposal.get('receipt','')).resolve()
                    if not receipt_path.is_relative_to(ROOT.resolve()) or not receipt_path.is_file():selected=None
                    else:
                        receipt=read_json(receipt_path)
                        request_path=receipt_path.parent/'request.json'
                        if not request_path.is_file():selected=None
                        else:
                            request=read_json(request_path)
                            if receipt.get('mode')!='actual_local_model' or receipt.get('selected_concept')!=selected or receipt.get('request_hash')!=digest(request) or request.get('source_quote')!=f['source'].get('quote'):selected=None
            e=next((e for e in self.entries if e['concept']==selected),None)
            p={'plan_id':'p_'+f['id'],'fragment_id':f['id'],'concept':selected,'source':f['source'],
               'retrieved_candidates':retrieved,'mapping_method':method,'temporal':temporal,
               'recorded_at':f.get('recorded_at'),'raw_value':f['value'],'value':f['value'],'unit':f.get('unit'),
               'object_candidates':[],'issues':[],'state':'pending','target':None,'decision_receipt':proposal.get('receipt') if proposal else None}
            if e is None:p['issues'].append('mapping_not_confirmed');plans.append(p);continue
            p['target']={'type':e['target_type'],'path':e['path'],'version':'5.2','rule':e['rule'],'rule_url':self.catalog['rules'][e['rule']]}
            p['issues'].extend(temporal.get('interpretation_errors',[]))
            if temporal.get('kind')=='withdrawal':
                p['state']='pending' if p['issues'] else 'lifecycle';plans.append(p);continue
            keys,reason=self.resolve(f,e);p['object_candidates']=keys
            if len(keys)!=1:p['issues'].append(reason)
            else:p['object_key']=keys[0]
            if len(keys)==1 and e.get('expand_relation'):
                p['target_object_keys']=[k for k,o in self.store.objects().items() if o['type']==e['target_type'] and o['relations'].get(e['expand_relation'])==keys[0]]
                if len(p['target_object_keys'])!=2:p['issues'].append('runway_directions_not_confirmed')
            if e.get('units'):
                if not p['unit']:p['issues'].append('missing_unit')
                elif p['unit'].upper() not in e['units']:p['issues'].append('unsupported_unit')
                else:p['unit']=p['unit'].upper()
            for c in e.get('required_context',[]):
                if not f.get('context',{}).get(c):p['issues'].append('missing_context:'+c)
            if e['kind']=='number':
                try:
                    v=float(p['value'])
                    if not __import__('math').isfinite(v) or v<e.get('min',0) or v>e.get('max',float('inf')):raise ValueError()
                    p['value']=int(v) if v.is_integer() else v
                except (ValueError,TypeError):p['issues'].append('invalid_numeric_value')
            elif e['kind']=='enum':
                if p['value'] not in e['values']:p['issues'].append('invalid_code')
                else:p['value']=e['values'][p['value']]
            elif e['kind']=='identity':
                try:p['value']=runway(p['value'])
                except ValueError:p['issues'].append('invalid_identity')
            elif e['kind']=='identifier':p['value']=str(p['value']).replace('-','')
            if temporal.get('kind')=='temporary':
                try:
                    if dt(temporal['start'])>=dt(temporal['end']):raise ValueError()
                except (ValueError,TypeError,KeyError):p['issues'].append('invalid_interval')
            elif temporal.get('kind')=='baseline':
                if not temporal.get('start'):p['issues'].append('unknown_baseline_date')
            else:p['issues'].append('unsupported_temporal_kind')
            if not p['issues']:p['state']='accepted'
            plans.append(p)
        # Conflicting observations remain alternatives, not last-write-wins.
        groups=defaultdict(list)
        for p in plans:
            if p['state']=='accepted' and p['temporal']['kind']=='baseline':groups[(p['object_key'],p['concept'])].append(p)
        for group in groups.values():
            values={(str(p['value']),p['unit']) for p in group}
            if len(values)>1:
                for p in group:p['state']='pending';p['issues'].append('conflicting_source_values_or_editions')
        return plans

def intervals(temporal):
    start=dt(temporal['start']);end=dt(temporal['end']);schedule=temporal.get('schedule')
    if end<=start:raise ValueError('Non-positive period')
    if not schedule:return [[start.isoformat(),end.isoformat()]]
    m=re.fullmatch(r'(?:DAILY\s+)?(\d{2})(\d{2})-(\d{2})(\d{2})',schedule)
    if not m:raise ValueError('Unsupported schedule')
    h1,mi1,h2,mi2=map(int,m.groups())
    if not(0<=h1<24 and 0<=h2<24 and 0<=mi1<60 and 0<=mi2<60):raise ValueError('Invalid daily time')
    day=start.replace(hour=0,minute=0,second=0,microsecond=0)-timedelta(days=1);out=[]
    if (end-start).days>366:raise ValueError('Schedule expansion exceeds research limit')
    while day<end:
        a=day+timedelta(hours=h1,minutes=mi1);b=day+timedelta(hours=h2,minutes=mi2)
        if b==a:raise ValueError('Ambiguous daily schedule')
        if b<a:b+=timedelta(days=1)
        if max(a,start)<min(b,end):out.append([max(a,start).isoformat(),min(b,end).isoformat()])
        day+=timedelta(days=1)
    return out

def build_events(plans):
    events=[];review=[]
    for p in plans:
        if p['state']!='accepted' or p['temporal']['kind']!='temporary':continue
        t=p['temporal']
        try:active=intervals(t)
        except ValueError as e:review.append({'plan_id':p['plan_id'],'issues':[str(e)]});continue
        events.append({'event_id':'e_'+p['fragment_id'],'object_key':p['object_key'],'concept':p['concept'],'value':p['value'],
           'notice_id':t.get('notice_id'),'airport':p['object_key'].split('|')[0],'lifecycle':t.get('lifecycle','N'),
           'reference':t.get('reference'),'published_start':t['start'],'published_end':t['end'],
           'intervals':active,'target_object_keys':p.get('target_object_keys',[p['object_key']]),'source_plans':[p['plan_id']],'recorded_at':p['recorded_at'],'withdrawals':[]})
    for p in plans:
        t=p['temporal'];kind=t.get('lifecycle')
        if kind not in ['C','R']:continue
        if p['issues'] or (kind=='R' and p['state']!='accepted'):continue
        ad=p['source'].get('original_notice',{}).get('source_text','')
        match=re.search(r'A\)\s*([A-Z]{4})',ad)
        airport=match[1] if match else p.get('object_key','').split('|')[0]
        targets=[e for e in events if e['notice_id']==t.get('reference') and e['airport']==airport]
        # Same-number collisions cannot be settled by arbitrary timestamp precedence.
        if len(targets)!=1:
            review.append({'plan_id':p['plan_id'],'issues':['lifecycle_target_not_unique'],'candidates':[e['event_id'] for e in targets]})
            if kind=='R':events[:]=[e for e in events if p['plan_id'] not in e['source_plans']]
            continue
        e=targets[0]
        if kind=='R' and e['object_key']!=p.get('object_key'):
            review.append({'plan_id':p['plan_id'],'issues':['replacement_object_changed_requires_review']})
            events[:]=[event for event in events if p['plan_id'] not in event['source_plans']]
            continue
        cutoff=dt(t['start']);e['withdrawals'].append({'plan_id':p['plan_id'],'effective_at':t['start'],'lifecycle':kind,'recorded_at':p['recorded_at']})
        e['intervals']=[[a,min(dt(b),cutoff).isoformat()] for a,b in e['intervals'] if dt(a)<min(dt(b),cutoff)]
    return events,review

def query(objects,plans,events,key,at):
    instant=dt(at);attrs={}
    for p in plans:
        if p['state']=='accepted' and p.get('object_key')==key and p['temporal']['kind']=='baseline':
            t=p['temporal']
            if dt(t['start'])<=instant and (not t.get('end') or instant<dt(t['end'])):
                attrs[p['concept']]={'value':p['value'],'unit':p['unit'],'plan_id':p['plan_id']}
    active=active_events(objects,events,key,instant)
    statuses={e['value'] for e in active}
    return {'object_key':key,'at':at,'status':next(iter(statuses)) if len(statuses)==1 else ('CONFLICT' if statuses else 'UNKNOWN'),
      'published_attributes':attrs,'active_events':[e['event_id'] for e in active],
      'completeness':'selected_sources_only','unknown_is_not_open':True}
