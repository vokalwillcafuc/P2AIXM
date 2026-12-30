import json,uuid
from .common import ROOT,sha,dt,read_json
from .encoding import E,NS,q,official_schema,read_xml_status

def check_sources(fragments):
    results=[]
    for f in fragments:
        s=f['source'];errors=[]
        p=(ROOT/s.get('path','')).resolve()
        if not p.is_relative_to(ROOT.resolve()) or not p.is_file():errors.append('missing_or_outside_project_source')
        elif sha(p)!=s.get('sha256'):errors.append('source_hash_mismatch')
        if s.get('text_path'):
            tp=(ROOT/s['text_path']).resolve()
            if not tp.is_relative_to(ROOT.resolve()) or not tp.is_file():errors.append('missing_evidence_text')
            else:
                text=tp.read_text(encoding='utf-8')
                if sha(tp)!=s['text_sha256']:errors.append('text_hash_mismatch')
                if text[s['char_start']:s['char_end']]!=s['quote']:errors.append('source_span_mismatch')
        elif s.get('original_notice') and p.is_file():
            found=False
            for line in p.read_text(encoding='utf-8').splitlines():
                x=json.loads(line)
                if x.get('record_id')==s['source_record_id'] and x.get('source_text')==s['quote']:found=True;break
            if not found:errors.append('notice_evidence_mismatch')
        else:errors.append('missing_source_locator')
        results.append({'fragment_id':f['id'],'passed':not errors,'errors':errors})
    return results

def validate_xml(root):
    xsd=official_schema();ok=xsd.validate(root)
    checks=[{'check':'official_5.2_XSD','passed':ok,'details':[str(e) for e in xsd.error_log]}]
    ids=[e.get(q('g','id')) for e in root.iter() if e.get(q('g','id'))];byid={e.get(q('g','id')):e for e in root.iter() if e.get(q('g','id'))}
    checks.append({'check':'unique_gml_ids','passed':len(ids)==len(set(ids))})
    refs=[];types={'associatedAirportHeliport':['AirportHeliport'],'usedRunway':['Runway'],'runwayDirection':['RunwayDirection'],'servedAirport':['AirportHeliport'],'theNavaidEquipment':['Localizer','Glidepath','DME','MarkerBeacon']}
    for el in root.iter():
        ref=el.get(q('x','href'))
        if ref:
            target=byid.get(ref[1:]) if ref.startswith('#') else None
            refs.append(target is not None and (E.QName(el).localname not in types or E.QName(target).localname in types[E.QName(el).localname]))
    checks.append({'check':'local_reference_resolution_and_types','passed':all(refs)})
    identifiers=root.xpath('//g:identifier/text()',namespaces=NS)
    checks.append({'check':'persistent_UUID4_identifiers','passed':len(identifiers)==len(set(identifiers)) and all(uuid.UUID(i).version==4 for i in identifiers)})
    periods=[]
    for ts in root.findall('m:hasMember/*/a:timeSlice/*',NS):
        start=ts.findtext('g:validTime/g:TimePeriod/g:beginPosition',namespaces=NS)
        end=ts.findtext('g:validTime/g:TimePeriod/g:endPosition',namespaces=NS)
        periods.append(bool(start) and (not end or dt(start)<dt(end)))
    checks.append({'check':'positive_explicit_intervals','passed':all(periods)})
    checks.append({'check':'no_invented_lifetime_or_normal_status','passed':not root.xpath('//a:featureLifetime|//a:operationalStatus[text()="NORMAL" or text()="OPEN"]',namespaces=NS)})
    return {'executed':checks,'not_checked':['Complete Digital NOTAM Event extension/scenario compliance','Full AIP dataset completeness','All international/national business rules','Independent operational accuracy','All overlapping-event and correction semantics']}

def source_acceptance(expected,objects,plans,events,queries,root):
    checks=[]
    for key in expected['features']:checks.append({'check':'source_feature:'+key,'passed':key in objects})
    for a in expected['attributes']:
        found=[p for p in plans if p.get('object_key')==a['object'] and p['concept']==a['concept'] and p['state']=='accepted']
        ok=bool(found) and all(p['value']==a['value'] and p['unit']==a['unit'] for p in found)
        feature=root.find(f"m:hasMember/*[g:identifier='{objects[a['object']]['uuid']}']",NS)
        paths={'runway.length':'nominalLength','runway.width':'nominalWidth','direction.true_bearing':'trueBearing'}
        vals=feature.xpath('./a:timeSlice/*[a:interpretation="BASELINE"]/a:'+paths[a['concept']],namespaces=NS)
        ok=ok and len(vals)==1 and float(vals[0].text)==a['value'] and vals[0].get('uom')==a['unit']
        checks.append({'check':'source_attribute:'+a['concept'],'passed':ok})
    for expected_query,query in zip(expected['queries'],queries):
        xmlstate=read_xml_status(root,objects[query['object_key']]['uuid'],query['at'])
        checks.append({'check':'source_and_XML_state:'+query['at'],'passed':query['status']==xmlstate==expected_query['status'],'expected':expected_query['status'],'query':query['status'],'xml':xmlstate})
    for c in expected['must_be_pending']:
        checks.append({'check':'required_pending:'+c,'passed':any(p['concept']==c and p['state']=='pending' for p in plans)})
    intervals=[i for e in events for i in e['intervals']]
    checks.append({'check':'source_effective_closure_interval','passed':len(intervals)==1 and all(dt(a)==dt(b) for a,b in zip(intervals[0],expected['effective_closure_after_withdrawal']))})
    return {'reference_status':expected['reference_status'],'checks':checks,'passed':all(c['passed'] for c in checks)}
