"""Source-driven legacy flow. No expectations or evaluation labels are read here."""
from pathlib import Path
from .common import read_json,write_json
from .adapters import load_records,parse_notam
from .store import Store
from .engine import Mapper,build_events,query
from .encoding import compile_xml,E
from .validation import check_sources,validate_xml

def execute_case(example,output,as_of=None,proposals=None,extra_input=None):
    example=Path(example);output=Path(output);output.mkdir(parents=True,exist_ok=True)
    manifest=read_json(example/'manifest.json');fragments=[]
    for item in manifest['inputs']:
        fragments.extend(load_records(example/item['path'],item.get('profile',{})))
    if extra_input:fragments.extend(load_records(extra_input,{}))
    if manifest.get('notam_database'):
        for row in read_json(example/manifest['notam_database'])['records']:
            fragments.append(parse_notam(row['record'],row['source']))
    checks=check_sources(fragments)
    if not all(c['passed'] for c in checks):
        write_json(output/'source_failures.json',checks)
        raise ValueError('Source evidence validation failed')
    store=Store(output/'registry.sqlite')
    try:
        inserted=sum(store.ingest(f) for f in fragments)
        active={f['id'] for f in fragments}
        current=[f for f in store.fragments(as_of) if f['id'] in active]
        plans=Mapper(store,proposals=read_json(proposals) if proposals else None).map(current)
        events,review=build_events(plans);objects=store.objects()
        root,trace=compile_xml(objects,plans,events)
        from .decisions import annotate
        annotate(plans,current,trace)
        queries=[query(objects,plans,events,item['object_key'],at)
                 for item in manifest.get('query_requests',[]) for at in item['times']]
        (output/'aixm.xml').write_bytes(E.tostring(root,xml_declaration=True,encoding='UTF-8',pretty_print=True))
        return dict(manifest=manifest,fragments=current,objects=objects,plans=plans,events=events,
                    review=review,root=root,trace=trace,queries=queries,source_checks=checks,
                    inserted=inserted,xml_validation=validate_xml(root))
    finally:store.close()
