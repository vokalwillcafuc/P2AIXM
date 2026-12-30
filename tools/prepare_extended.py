"""Freeze independent reference facts and construct heterogeneous input fixtures.

This evaluator uses stdlib ElementTree and an explicit evaluation scope; it does
not import the production mapper, compiler, units, or mapping catalog.
"""
import csv,json,hashlib,sys,copy
import xml.etree.ElementTree as ET
from decimal import Decimal,InvalidOperation
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
NS={'a':'http://www.aixm.aero/schema/5.1.1','g':'http://www.opengis.net/gml/3.2','x':'http://www.w3.org/1999/xlink','i':'http://www.w3.org/2001/XMLSchema-instance'}
def write(p,obj):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
# Declared before execution. These paths are a bounded cross-version projection.
SCOPE={
 'AirportHeliport':'designator name locationIndicatorICAO'.split(),
 'Runway':'designator type nominalLength nominalWidth associatedAirportHeliport'.split(),
 'RunwayDirection':'designator trueBearing usedRunway'.split(),
 'VOR':'designator name type frequency'.split(), 'DME':'designator name type channel'.split(),
 'Airspace':['type','designator','name']+[f'geometryComponent/AirspaceGeometryComponent/theAirspaceVolume/AirspaceVolume/{f}' for f in ['upperLimit','upperLimitReference','lowerLimit','lowerLimitReference']],
 'DesignatedPoint':'designator type name'.split(),
 'Route':'designatorPrefix designatorSecondLetter designatorNumber name type'.split(),
 'RouteSegment':['length','trueTrack','start/EnRouteSegmentPoint/pointChoice_fixDesignatedPoint','routeFormed','end/EnRouteSegmentPoint/pointChoice_fixDesignatedPoint'],
 'Taxiway':'designator type width length associatedAirportHeliport'.split(),
 'Apron':'name associatedAirportHeliport'.split(),
 'VerticalStructure':['name','type','lighted','part/VerticalStructurePart/verticalExtent','part/VerticalStructurePart/type','part/VerticalStructurePart/mobile']}
NUMERIC={'nominalLength','nominalWidth','trueBearing','frequency','designatorNumber','length','trueTrack','width','verticalExtent','upperLimit','lowerLimit'}
DISTANCE={'nominalLength','nominalWidth','length','width','verticalExtent'}
def normalized(value,unit,leaf):
    if leaf not in NUMERIC:return value,unit
    n=Decimal(value)
    if leaf in DISTANCE and unit in {'M','FT','KM','NM'}:
        n*=dict(M=Decimal(1),FT=Decimal('0.3048'),KM=Decimal(1000),NM=Decimal(1852))[unit];unit='M'
    if leaf=='frequency' and unit in {'HZ','KHZ','MHZ'}:
        n*=dict(HZ=Decimal(1),KHZ=Decimal(1000),MHZ=Decimal(1000000))[unit];unit='HZ'
    return format(n.normalize(),'f'),unit
def main():
    source=ROOT/'materials/reference/Donlon_ALL_Baseline.xml';data=source.read_bytes();root=ET.fromstring(data)
    all_features={f.findtext('g:identifier',namespaces=NS):f for f in root.iter() if f.find('g:identifier',NS) is not None}
    assert hashlib.sha256(data).hexdigest()==read(ROOT/'materials/reference/provenance.json')['sha256']
    from collections import Counter
    write(ROOT/'outputs/A2/scope.json',dict(Counter(f.tag.split('}')[-1] for f in all_features.values())))
    selected=[]
    for typ in SCOPE:
        selected.extend([key for key,f in all_features.items() if f.tag=='{'+NS['a']+'}'+typ])
    for key in selected:
        feature=all_features[key];typ=feature.tag.split('}')[-1];ts=feature.find('a:timeSlice/a:'+typ+'TimeSlice',NS)
        for path in SCOPE[typ]:
            for el in ts.findall('/'.join('a:'+p for p in path.split('/')),NS):
                ref=el.get('{'+NS['x']+'}href','').removeprefix('urn:uuid:')
                if ref in all_features and all_features[ref].tag.split('}')[-1] in SCOPE and ref not in selected:selected.append(ref)
    dest=ROOT/'examples/expanded';dest.mkdir(parents=True,exist_ok=True)
    subset=ET.Element('{'+NS['a']+'}ReferenceSubset')
    for key in selected:subset.append(copy.deepcopy(all_features[key]))
    subsetbytes=ET.tostring(subset,encoding='utf-8',xml_declaration=True)
    (dest/'donlon_subset_5_1_1.xml').write_bytes(subsetbytes)
    source_rel='examples/expanded/donlon_subset_5_1_1.xml';sourcehash=hashlib.sha256(subsetbytes).hexdigest()
    registry=[];rows=[];facts=[];omitted=[];versionmap=[]
    for key in selected:
        f=all_features[key];typ=f.tag.split('}')[-1];ts=f.find('a:timeSlice/a:'+typ+'TimeSlice',NS)
        start=ts.findtext('g:validTime/g:TimePeriod/g:beginPosition',namespaces=NS)
        end=ts.findtext('g:validTime/g:TimePeriod/g:endPosition',namespaces=NS) or None
        aliases=[el.text for name in ['designator','name','locationIndicatorICAO'] for el in ts.findall('a:'+name,NS) if el.text]
        loc=f'//*[@g:identifier="{key}"]' # display only; executable locator below uses child identifier
        prefix=f'//a:{typ}[g:identifier="{key}"]/a:timeSlice/a:{typ}TimeSlice'
        src={'path':source_rel,'sha256':sourcehash,'kind':'official_fictitious_xml_projection','original_identifier':key,
             'locator':f'//a:{typ}[g:identifier="{key}"]/g:identifier','quote':key,'source_version':'5.1.1'}
        registry.append({'key':'urn:uuid:'+key,'identifier':key,'type':typ,'confirmed':True,'scope':'DONLON',
                         'aliases':aliases,'valid_from':start,'valid_to':end,'source':src})
        for path in SCOPE[typ]:
            xp='/'.join('a:'+p for p in path.split('/'));els=ts.findall(xp,NS)
            if not els:omitted.append({'object':key,'path':path,'reason':'absent_in_source'});continue
            for ordinal,el in enumerate(els,1):
                ref=el.get('{'+NS['x']+'}href');nil=el.get('{'+NS['i']+'}nil')=='true'
                value=ref or el.text;unit=el.get('uom');ctx={}
                if path.startswith(('part/','geometryComponent/')):
                    first=xp.split('/')[0]
                    ordinal=next(i for i,parent in enumerate(ts.findall(first,NS),1) if el in parent.iter())
                    ctx['occurrence']=ordinal
                if nil:ctx['nil_reason']=el.get('nilReason','unspecified');value=None
                label=typ+' '+path.split('/')[-1]
                # repeated leaf labels in different nested structures use a qualified concept.
                if path.count('/'):label=typ+'.'+path.replace('/','.')
                if typ=='VerticalStructure' and path=='type':label='VerticalStructure.type'
                row={'label':label,'value':value,'unit':unit,'object_hints':{'reference_key':'urn:uuid:'+key,'type':typ},
                     'temporal':{'kind':'baseline','start':start,'end':end},'context':ctx,
                     'source':{**src,'locator':prefix+'/'+(xp.replace('/',f'[{ordinal}]/',1) if ctx else xp),'quote':value,'quote_attribute':'href' if ref else None},
                     'method':'constructed_from_official_reference_not_product_extraction'}
                rows.append(row)
                expected={'object_key':'urn:uuid:'+key,'type':typ,'path':path,'value':value,'unit':unit,'start':start,'end':end,'reference':bool(ref)}
                expected['occurrence']=ordinal
                if nil:
                    expected['expected_outcome']='encoded';expected['nil_reason']=el.get('nilReason')
                elif value in ('GND','UNL') and typ=='Airspace':expected['expected_outcome']='encoded'
                elif value is None:expected['expected_outcome']='pending_nil'
                else:
                    try:expected['value'],expected['unit']=normalized(value,unit,path.split('/')[-1]);expected['expected_outcome']='encoded'
                    except InvalidOperation:expected['expected_outcome']='pending_symbolic_number'
                facts.append(expected)
                versionmap.append({'source_version':'5.1.1','target_version':'5.2','type':typ,'source_path':path,'target_path':path,
                                   'action':'selected_common_property_projection','excluded':'all unlisted properties, geometry, lifetime and full dataset conformance'})
    write(dest/'registry.json',registry)
    # A table, a label-style record set, and database exports contain identical semantics.
    sets=[rows[i::3] for i in range(3)]
    with (dest/'table.csv').open('w',encoding='utf-8',newline='') as file:
        names=['field','reading','uom','owner','temporal','context','source','method'];w=csv.DictWriter(file,fieldnames=names);w.writeheader()
        for r in sets[0]:w.writerow({'field':r['label'],'reading':r['value'] if r['value'] is not None else '',
             'uom':r['unit'] or '', 'owner':json.dumps(r['object_hints']),**{k:json.dumps(r[k]) for k in ['temporal','context','source']},'method':r['method']})
    write(dest/'labels.json',{'observations':sets[1]});(dest/'database.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in sets[2]),encoding='utf8')
    write(dest/'manifest.json',{'case':'DONLON_scoped_projection','target_version':'5.2','source_version':'5.1.1',
         'registry':'registry.json','inputs':[{'path':'table.csv','profile':{'label':'field','value':'reading','unit':'uom','object_hints':'owner'}},
         {'path':'labels.json','profile':{'records_key':'observations'}},{'path':'database.jsonl','profile':{}}],
         'queries':[],'scope':'Constructed fragments from official fictitious XML; no object disambiguation or extraction accuracy claim'})
    expected={'scope':SCOPE,'source_sha256':hashlib.sha256(data).hexdigest(),'facts':facts,'omitted':omitted,
              'selected_feature_count':len(selected),'source_feature_count':len(all_features),'prepared_before_v03_A2_run':True,
              'reader':'stdlib ElementTree independent of production mapping/encoding','limitations':'Shared declared scope; not an independent expert semantic oracle'}
    if (dest/'reference_expected.json').exists() and read(dest/'reference_expected.json')!=expected:
        raise ValueError('Frozen reference differs: create a separately versioned evaluation, do not overwrite')
    write(dest/'reference_expected.json',expected)
    (dest/'reference_expected.sha256').write_text(hashlib.sha256((dest/'reference_expected.json').read_bytes()).hexdigest()+'\n')
    write(dest/'version_projection.json',versionmap)
    write(dest/'source_manifest.json',read(ROOT/'materials/reference/provenance.json'))
    (dest/'DONLON_LICENSE').write_bytes((ROOT/'materials/reference/DONLON_LICENSE').read_bytes())
    print({'selected_features':len(selected),'facts':len(facts),'out_of_scope_or_absent':len(omitted)})
if __name__=='__main__':main()
