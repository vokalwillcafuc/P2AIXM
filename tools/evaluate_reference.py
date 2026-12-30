"""Independent semantic projection reader; no production mapper/compiler imports."""
import sys,json,hashlib,xml.etree.ElementTree as ET
from decimal import Decimal
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(path):return json.loads(path.read_text(encoding='utf-8-sig'))
def evaluate(output,reference=None):
    reference=reference or ROOT/'examples/public/reference_expected.json'
    if hashlib.sha256(reference.read_bytes()).hexdigest() != reference.with_suffix('.sha256').read_text().strip():
        raise ValueError('Reference checksum mismatch: '+str(reference))
    expected=read(reference)
    if reference.parent.name=='public':
        # The legacy subset is frozen. Recover only explicit nil reasons from the reference XML.
        source=ET.parse(reference.parent/'donlon_subset_5_1_1.xml')
        src={x.findtext('{*}identifier'):x for x in source.getroot()}
        for f in expected['facts']:
            if f['expected_outcome']=='pending_nil':
                el=src[f['object_key'][9:]].find('{*}timeSlice/*/'+'/'.join('{*}'+k for k in f['path'].split('/')))
                assert el.get('{http://www.w3.org/2001/XMLSchema-instance}nil')=='true'
                f['nil_reason']=el.attrib['nilReason'];f['expected_outcome']='encoded'
            if f['type']=='Airspace' and f['value'] in ('GND','UNL'):f['expected_outcome']='encoded'
    # Independent, explicitly versioned comparison. Never edit the original fixture.
    for f in expected['facts']:
        if f['path']=='type' and f['type']=='Airspace':
            if f['value']=='HTZ':f.update(value='FIZ',local_type='HTZ')
            if f['value']=='OTHER:MOA':f['value']='MOA'
        if f['type']=='VerticalStructure' and f['path'].split('/')[-1]=='type' and f['value']=='NATURAL_HIGHPOINT':
            f['value']='TERRAIN_HIGHPOINT'
    report=read(output/'report.json')
    ns={'a':'http://www.aixm.aero/schema/5.2','g':'http://www.opengis.net/gml/3.2','m':'http://www.aixm.aero/schema/5.2/message','x':'http://www.w3.org/1999/xlink'}
    root=ET.parse(output/('aixm.xml' if report['generated_xml'] else 'candidate.invalid.xml')).getroot()
    features={f.findtext('g:identifier',namespaces=ns):f for f in root.findall('m:hasMember/*',ns)}
    xmlids={f.get('{'+ns['g']+'}id'):'urn:uuid:'+uid for uid,f in features.items()}
    plans=read(output/'mapping_plans.json');checks=[]
    for f in expected['facts']:
        uid=f['object_key'].removeprefix('urn:uuid:');feature=features.get(uid)
        ts=feature.find('a:timeSlice/a:'+f['type']+'TimeSlice',ns) if feature is not None else None
        vals=ts.findall('/'.join('a:'+s for s in f['path'].split('/')),ns) if ts is not None else []
        if f.get('occurrence') and f['path'].startswith(('part/','geometryComponent/')) and ts is not None:
            path=f['path'].split('/')
            groups=ts.findall('a:'+path[0],ns)
            i=f['occurrence']-1
            vals=groups[i].findall('/'.join('a:'+s for s in path[1:]),ns) if len(groups)>i else []
        related=[p for p in plans if p.get('object_key')==f['object_key'] and p.get('target') and p['target']['path']==f['path']]
        if f['expected_outcome']!='encoded':
            ok=not vals and any(p['state']=='pending' for p in related)
        else:
            ok=len(vals)==1
            if ok:
                el=vals[0];value=xmlids.get(el.get('{'+ns['x']+'}href','').removeprefix('#')) if f['reference'] else el.text
                ok=value==f['value'] and el.get('uom')==f['unit']
                ok=ok and el.get('nilReason')==f.get('nil_reason') and (el.get('{http://www.w3.org/2001/XMLSchema-instance}nil')=='true')==('nil_reason' in f)
                if 'local_type' in f:ok=ok and ts.findtext('a:localType',namespaces=ns)==f['local_type']
                start=ts.findtext('g:validTime/g:TimePeriod/g:beginPosition',namespaces=ns)
                end=ts.findtext('g:validTime/g:TimePeriod/g:endPosition',namespaces=ns) or None
                ok=ok and start==f['start'] and end==f['end']
        checks.append({'occurrence':f.get('occurrence',1),'type':f['type'],'nil_reason':f.get('nil_reason'),'is_nil':'nil_reason' in f,'expected':f['value'],'object':f['object_key'],'path':f['path'],'expected_outcome':f['expected_outcome'],'passed':ok,'reference':f['reference']})
    enc=[c for c in checks if c['expected_outcome']=='encoded'];held=[c for c in checks if c['expected_outcome']!='encoded'];rels=[c for c in enc if c['reference']]
    result={'experiment':'A_reference_reconstruction','reference_kind':'official_fictitious_5.1.1_scoped_projection_to_5.2',
      'source_features_total':expected['source_feature_count'],'selected_features':expected['selected_feature_count'],
      'declared_fact_attempts':len(checks),'encoded_reference_facts':{'passed':sum(c['passed'] for c in enc),'total':len(enc)},
      'expected_pending':{'passed':sum(c['passed'] for c in held),'total':len(held)},
      'relations':{'passed':sum(c['passed'] for c in rels),'total':len(rels)},
      'predeclared_absent_or_repeated_paths':expected['omitted'],'checks':checks,
      'generated_xml':int(report['generated_xml']),'attempted_datasets':1,
      'xsd_passed':int(report['validation']['executed'][0]['passed']),
      'all_passed':all(c['passed'] for c in checks) and report['generated_xml'],
      'limitations':['Explicit source identifiers retained; not entity-disambiguation accuracy','Constructed inputs; not product extraction accuracy',
                    'Only selected common fields projected; not full 5.1.1 conversion','Independent code, shared declared evaluation scope']}
    (output/'experiment_A.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print({k:result[k] for k in ['encoded_reference_facts','expected_pending','relations','all_passed']})
    return result
if __name__=='__main__':raise SystemExit(0 if evaluate(Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'outputs/reference')['all_passed'] else 1)
