"""Synthetic software checks; never reported as operational accuracy."""
import copy,json,tempfile,unittest,random
from pathlib import Path
from p2aixm.adapters import fragment,load_records
from p2aixm.common import read_json,digest
from p2aixm.catalog_flow import execute,query_catalog
from p2aixm.encoding import E,NS,q,official_schema
from p2aixm.ai import StubProvider,OfflineProvider,check_proposal

START='2025-11-01T00:00:00Z'
def registry(key,typ,scope='TEST',alias=''):
    return {'key':key,'type':typ,'confirmed':True,'scope':scope,'aliases':[alias] if alias else [],
            'valid_from':START,'valid_to':None,'source':{'kind':'synthetic_test','fixture':'catalog-v02'}}
def fact(key,label,value,unit=None,temporal=None):
    return fragment({'kind':'synthetic_test','fixture':'catalog-v02'},label,value,{'reference_key':key},unit,
                    temporal or {'kind':'baseline','start':START,'end':None},method='synthetic_test')
def fixture():
    reg=[registry('TEST|AD','AirportHeliport'),registry('TEST|RWY','Runway'),registry('TEST|DIR','RunwayDirection'),
         registry('TEST|AIR','Airspace'),registry('TEST|VOR','VOR'),registry('TEST|DME','DME')]
    fs=[fact('TEST|AD','AirportHeliport locationIndicatorICAO','ZZZZ'),
        fact('TEST|RWY','Runway designator','09/27'),fact('TEST|RWY','Runway nominalLength',1000,'FT'),
        fact('TEST|RWY','Runway associatedAirportHeliport','TEST|AD'),
        fact('TEST|DIR','RunwayDirection designator','09'),fact('TEST|DIR','RunwayDirection usedRunway','TEST|RWY'),
        fact('TEST|AIR','Airspace designator','TEST1'),fact('TEST|AIR','Airspace type','R'),
        fact('TEST|VOR','VOR designator','TES'),fact('TEST|DME','DME designator','TDM')]
    return reg,fs

class CatalogTests(unittest.TestCase):
    def setUp(self):self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)
    def tearDown(self):self.temp.cleanup()
    def test_structured_source_locators(self):
        from unittest.mock import patch
        from p2aixm.catalog_flow import verify_sources
        from p2aixm.common import sha
        jp=self.root/'source.json';jp.write_text('{"rows":[{"value":1000,"unit":"FT"}]}')
        cp=self.root/'source.csv';cp.write_text('value,unit\n1000,FT\n')
        sources=[{'kind':'structured_json','path':'source.json','sha256':sha(jp),'locator':'/rows/0/value','unit_locator':'/rows/0/unit'},
                 {'kind':'structured_csv','path':'source.csv','sha256':sha(cp),'row':0,'field':'value','unit_field':'unit'}]
        fs=[fact('TEST|RWY','Runway nominalLength',1000,'FT') for _ in sources]
        for f,s in zip(fs,sources):f['source']=s
        with patch('p2aixm.catalog_flow.ROOT',self.root):
            self.assertTrue(all(not r['errors'] for r in verify_sources(fs)))
            fs[0]['value']=999;self.assertIn('source_value_mismatch',verify_sources(fs)[0]['errors'])
    def test_malformed_source_is_pending_evidence(self):
        from unittest.mock import patch
        from p2aixm.catalog_flow import verify_sources
        p=self.root/'bad.xml';p.write_text('<invalid')
        f=fact('TEST|RWY','Runway nominalLength',1000,'FT');f['source']={'path':'bad.xml','kind':'xml'}
        with patch('p2aixm.catalog_flow.ROOT',self.root):
            self.assertIn('unreadable_or_unsupported_source',verify_sources([f])[0]['errors'])
    def run_case(self,reg,fs,name='case'):
        out=self.root/name;r=execute(reg,fs,out)
        self.assertTrue(r['all_executed_checks_passed'],r['validation'])
        return r,read_json(out/'mapping_plans.json'),read_json(out/'events.json'),read_json(out/'objects.json')
    def accepted(self,plans):
        return sorted((p['object_key'],p['concept'],str(p['value']),p['unit'] or '') for p in plans if p['state']=='accepted')
    def test_duplicate_is_idempotent(self):
        reg,fs=fixture();a=self.run_case(reg,fs);b=self.run_case(reg,fs+fs)
        self.assertEqual(b[0]['new_fragments'],0);self.assertEqual(a[3],b[3]);self.assertEqual(self.accepted(a[1]),self.accepted(b[1]))
    def test_order_invariance(self):
        reg,fs=fixture();a=self.run_case(reg,fs,'a');random.Random(42).shuffle(fs);reg.reverse();b=self.run_case(reg,fs,'b')
        self.assertEqual(self.accepted(a[1]),self.accepted(b[1]))
    def test_equivalent_unit_conversion(self):
        reg,fs=fixture();a=self.run_case(reg,fs,'a');fs[2]=fact('TEST|RWY','Runway nominalLength','304.8','M');b=self.run_case(reg,fs,'b')
        self.assertEqual(self.accepted(a[1]),self.accepted(b[1]))
    def test_split_and_grouped_records(self):
        reg,fs=fixture();a=self.run_case(reg,fs,'split')
        grouped=[]
        for f in fs:
            grouped.append({'object_hints':f['object_hints'],'source':f['source'],'temporal':f['temporal'],
             'method':'synthetic_test','fields':[{'label':f['label'],'value':f['value'],'unit':f['unit']}]})
        # Merge two adjacent assertions belonging to the same runway into one table record.
        grouped[1]['fields']+=grouped[2]['fields'];del grouped[2]
        p=self.root/'groups.json';p.write_text(json.dumps(grouped),encoding='utf-8')
        b=self.run_case(reg,load_records(p,{'expand_fields':'fields'}),'grouped')
        self.assertEqual(self.accepted(a[1]),self.accepted(b[1]))
    def test_replacement_changes_interval_without_order_dependency(self):
        reg,fs=fixture();base={'kind':'temporary','start':'2025-11-02T00:00:00Z','end':'2025-11-02T05:00:00Z','notice_id':'N1','lifecycle':'N'}
        fs += [fact('TEST|AIR','Airspace temporary status','ACTIVE',temporal=base),
               fact('TEST|AIR','Airspace temporary status','INACTIVE',temporal={**base,'notice_id':'R1','lifecycle':'R','reference':'N1','start':'2025-11-02T03:00:00Z'})]
        a=self.run_case(reg,fs,'a');b=self.run_case(reg,list(reversed(fs)),'b')
        for at,status in [('2025-11-02T02:59:59Z','ACTIVE'),('2025-11-02T03:00:00Z','INACTIVE'),('2025-11-02T05:00:00Z','UNKNOWN')]:
            for r,ps,events,objects in [a,b]:self.assertEqual(query_catalog(objects,ps,events,'TEST|AIR',at)['status'],status)
    def test_missing_unit_pending(self):
        reg,fs=fixture();fs[2]=fact('TEST|RWY','Runway nominalLength',1000)
        r,p,_,_=self.run_case(reg,fs);self.assertTrue(any('missing_unit' in x['issues'] for x in p))
    def test_conflict_holds_both(self):
        reg,fs=fixture();fs.append(fact('TEST|RWY','Runway nominalLength',1001,'FT'))
        _,ps,_,_=self.run_case(reg,fs);p=[x for x in ps if x['concept']=='Runway.nominalLength']
        self.assertEqual(len(p),2);self.assertTrue(all(x['state']=='pending' for x in p))
    def test_missing_baseline_not_invented(self):
        reg,fs=fixture();fs.append(fact('ABSENT','Runway designator','01/19'))
        _,ps,_,objects=self.run_case(reg,fs);self.assertNotIn('ABSENT',objects);self.assertTrue(any('object_not_uniquely_identified' in x['issues'] for x in ps))
    def test_wrong_relation_type_held(self):
        reg,fs=fixture();fs[3]=fact('TEST|RWY','Runway associatedAirportHeliport','TEST|AIR')
        _,ps,_,_=self.run_case(reg,fs);self.assertTrue(any('reference_type_mismatch' in x['issues'] for x in ps))
    def test_missing_reference_held(self):
        reg,fs=fixture();fs[3]=fact('TEST|RWY','Runway associatedAirportHeliport','MISSING')
        _,ps,_,_=self.run_case(reg,fs);self.assertTrue(any('unresolved_reference' in x['issues'] for x in ps))
    def test_bad_enum_held(self):
        reg,fs=fixture();fs[7]=fact('TEST|AIR','Airspace type','BANANA')
        _,ps,_,_=self.run_case(reg,fs);self.assertTrue(any('invalid_code' in x['issues'] for x in ps))
    def test_ambiguous_alias_held(self):
        reg,fs=fixture();reg += [registry('A','Taxiway','ZZZZ','A'),registry('B','Taxiway','ZZZZ','A')]
        f=fact('A','Taxiway width',10,'M');f['object_hints']={'scope':'ZZZZ','type':'Taxiway','alias':'A'};fs.append(f)
        _,ps,_,_=self.run_case(reg,fs);self.assertTrue(any(len(x['object_candidates'])==2 and x['state']=='pending' for x in ps))
    def test_same_alias_different_airport(self):
        reg,fs=fixture();reg += [registry('A','Taxiway','ZZZA','A'),registry('B','Taxiway','ZZZB','A')]
        for key,scope in [('A','ZZZA'),('B','ZZZB')]:
            f=fact(key,'Taxiway designator','A');f['object_hints']={'scope':scope,'type':'Taxiway','alias':'A'};fs.append(f)
        _,ps,_,_=self.run_case(reg,fs);self.assertEqual({p['object_key'] for p in ps if p['concept']=='Taxiway.designator'},{'A','B'})
    def test_airspace_schedule_cancel_and_xml(self):
        reg,fs=fixture();t={'kind':'temporary','start':'2025-11-02T00:00:00Z','end':'2025-11-04T00:00:00Z','schedule':'DAILY 0300-0500','notice_id':'N1','lifecycle':'N'}
        fs.append(fact('TEST|AIR','Airspace temporary status','ACTIVE',temporal=t))
        fs.append(fact('TEST|AIR','Airspace temporary status','ACTIVE',temporal={'kind':'withdrawal','start':'2025-11-03T04:00:00Z','reference':'N1','lifecycle':'C'}))
        _,ps,events,objects=self.run_case(reg,fs);root=E.parse(str(self.root/'case/aixm.xml'))
        for at,expected in [('2025-11-02T02:59:59Z','UNKNOWN'),('2025-11-02T03:00:00Z','ACTIVE'),('2025-11-03T04:00:00Z','UNKNOWN')]:
            self.assertEqual(query_catalog(objects,ps,events,'TEST|AIR',at)['status'],expected)
        slices=root.xpath('//a:AirspaceTimeSlice[a:interpretation="TEMPDELTA"]',namespaces=NS)
        self.assertEqual(len(slices),2);self.assertEqual(slices[-1].findtext('g:validTime/g:TimePeriod/g:endPosition',namespaces=NS),'2025-11-03T04:00:00+00:00')
    def test_equipment_temporaries_encode(self):
        reg,fs=fixture()
        for typ in ['VOR','DME']:
            fs.append(fact('TEST|'+typ,typ+' temporary status','UNSERVICEABLE',temporal={'kind':'temporary','start':'2025-11-02T00:00:00Z','end':'2025-11-02T01:00:00Z'}))
        r,_,events,_=self.run_case(reg,fs);self.assertEqual(len(events),2)
    def test_bad_interval_pending(self):
        reg,fs=fixture();fs.append(fact('TEST|AIR','Airspace temporary status','ACTIVE',temporal={'kind':'temporary','start':START,'end':START}))
        _,ps,events,_=self.run_case(reg,fs);self.assertFalse(events);self.assertTrue(any('invalid_time_or_schedule' in x['issues'] for x in ps))
    def test_unknown_baseline_time_held(self):
        reg,fs=fixture();reg[0]['valid_from']=None
        _,ps,_,_=self.run_case(reg,fs);self.assertTrue(any('object_not_uniquely_identified' in x['issues'] for x in ps))
    def test_permanent_change_not_silently_temporary(self):
        reg,fs=fixture();fs.append(fact('TEST|RWY','Runway nominalLength',2000,'M',{'kind':'permanent','start':START}))
        _,ps,_,_=self.run_case(reg,fs);self.assertTrue(any('unsupported_temporal_kind' in x['issues'] for x in ps))
    def test_stub_not_actual_model(self):
        request={'candidates':[{'concept':'x'}]};response=StubProvider('x').propose(request)
        self.assertFalse(check_proposal(request,response));self.assertTrue(check_proposal(request,response,allow_stub=True))
        self.assertEqual(OfflineProvider().propose(request)['mode'],'not_connected')
    def test_source_mismatch_pending(self):
        reg,fs=fixture();fs[2]['source']={'kind':'external','path':'missing.xml'}
        _,ps,_,_=self.run_case(reg,fs);self.assertTrue(any('missing_or_external_source' in x['issues'] for x in ps))
    def test_registry_conflict_does_not_merge(self):
        reg,fs=fixture();bad=copy.deepcopy(reg[1]);bad['aliases']=['OTHER'];reg.append(bad)
        r,ps,_,objects=self.run_case(reg,fs);self.assertNotIn('TEST|RWY',objects)
    def test_xml_schema_rejects_injected_illegal_enum(self):
        reg,fs=fixture();self.run_case(reg,fs);root=E.parse(str(self.root/'case/aixm.xml'))
        root.find('.//a:Airspace/a:timeSlice/a:AirspaceTimeSlice/a:type',NS).text='BANANA'
        self.assertFalse(official_schema().validate(root))

if __name__=='__main__':unittest.main()
