"""Controlled association with isolated reference labels. Never supplies an answer to the resolver."""
import sys,json,random,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from p2aixm.common import read_json,write_json
from p2aixm.decisions import resolve

def main():
    src=ROOT/'examples/expanded'
    rows=read_json(src/'registry.json')
    import xml.etree.ElementTree as ET
    ref=ET.parse(src/'donlon_subset_5_1_1.xml').getroot()
    # Reconstruct the scope dictionary from published links alone.
    parent={};airports={}
    for f in ref:
        k='urn:uuid:'+f.findtext('{*}identifier')
        if f.tag.endswith('}AirportHeliport'):
            ad=f.findtext('.//{*}designator')
            if ad:airports[k]=ad
        for role in ('associatedAirportHeliport','usedRunway'):
            el=f.find('.//{*}'+role)
            if el is not None:parent[k]=el.get('{http://www.w3.org/1999/xlink}href')
    registry={}
    for r in rows:
        k=r['key']; owner=parent.get(k)
        scope=airports.get(parent.get(owner,owner),'DONLON')
        registry[k]=dict(type=r['type'],aliases=r['aliases'],scope=scope)
    # Balanced controls with and without a distinguishing airport.
    controls={'control-'+str(i):dict(type='Taxiway',scope=scope,aliases=['A']) for i,scope in enumerate(['SYN1','SYN2'])}
    controls.update({'control-'+str(i+2):dict(type='Taxiway',scope='SYN3',aliases=['B']) for i in range(2)})
    queue=[]
    for k,r in registry.items():
        label=next(iter(r['aliases']),None)
        h=dict(type=r['type'],alias=label,scope=r['scope'])
        for cond,v in [('A3-1',{'reference_key':k,'type':r['type']}),('A3-2',h),('A3-3',dict(h,scope='DONLON')),('A3-5',dict(h,scope=None))]:
            if cond!='A3-1':
                assert set(v)=={'type','alias','scope'} and 'uuid:' not in str(v)
            queue.append((cond,k,v))
    for k,r in controls.items():
        queue.append(('A3-4',k,dict(type='Taxiway',scope=r['scope'],alias=r['aliases'][0])))
    registry.update(controls)
    random.Random(432).shuffle(queue)
    # Expected identifiability is precomputed from source collisions, separate from search.
    index=collections.defaultdict(set)
    for k,r in registry.items():
        for name in r['aliases']:index[(r['scope'],r['type'],name)].add(k)
    truth=[]
    for cond,k,h in queue:
        if cond=='A3-1':expected='match'
        elif not h.get('alias'):expected='unresolvable_reference'
        elif index[(h['scope'],h['type'],h['alias'])]=={k}:expected='match'
        else:expected='defer'
        truth.append(dict(condition=cond,expected=expected,source=k))
    dest=ROOT/'outputs/association'
    write_json(dest/'reference.json',truth)
    write_json(dest/'inputs.json',[h for _,_,h in queue])
    raw=[resolve(registry,h) for _,_,h in queue]
    summary={};out=[]
    for ref,candidates in zip(truth,raw):
        pred=candidates[0] if len(candidates)==1 else None
        if ref['expected']=='unresolvable_reference':result=ref['expected']
        elif pred:result='correct' if ref['source']==pred and ref['expected']=='match' else 'incorrect'
        elif ref['expected']=='defer':result='correct_deferral'
        else:result='unnecessary_deferral'
        c=summary.setdefault(ref['condition'],collections.Counter())
        c[result]+=1;c['total']+=1;c['identifiable']+=int(ref['expected']=='match')
        out.append(dict(**ref,candidates=candidates,verdict=result))
    for c in summary.values():
        c['precision_den']=c['correct']+c['incorrect']
        c['precision']=c['correct']/c['precision_den'] if c['precision_den'] else None
        c['recall']=c['correct']/c['identifiable'] if c['identifiable'] else None
    write_json(dest/'results.json',out);write_json(dest/'summary.json',summary)
    print(json.dumps(summary))
if __name__=='__main__':main()
