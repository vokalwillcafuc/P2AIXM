"""Synthetic unit fixtures are isolated from real-source demonstration results."""
import copy,tempfile,unittest
from pathlib import Path
from p2aixm.adapters import fragment,parse_notam
from p2aixm.store import Store
from p2aixm.engine import Mapper,build_events,query,intervals
from p2aixm.common import dt

class CoreTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.store=Store(Path(self.temp.name)/'db.sqlite')
        self.source={'path':'synthetic_test_only','quote':'synthetic','fixture':True}
        self.ident=fragment(self.source,'runway pair','10/28',{'airport':'KATL'},temporal={'kind':'baseline','start':'2024-09-05','end':None})
    def tearDown(self):self.store.close();self.temp.cleanup()
    def map(self,fs):
        for f in fs:self.store.ingest(f)
        return Mapper(self.store).map(self.store.fragments())
    def make_notice(self,ident='A0001/24',kind='N',ref='',start='2409060330',end='2409061030',e='ATL RWY 10/28 CLSD',d=None):
        text=f'({ident} NOTAM{kind} {ref}\nA) KATL\nB) {start}\n'
        if kind!='C':text+=f'C) {end}\n'
        if d:text+='D) '+d+'\n'
        text+='E) '+e+'\n)'
        return parse_notam({'source_text':text,'record_id':ident},self.source)
    def test_duplicate_ingest_and_persistent_uuid(self):
        self.assertTrue(self.store.ingest(self.ident));self.assertFalse(self.store.ingest(self.ident))
        m=Mapper(self.store);m.map(self.store.fragments());a=self.store.objects();m.map(self.store.fragments());self.assertEqual(a,self.store.objects())
    def test_source_id_collision_rejected(self):
        self.store.ingest(self.ident);other=copy.deepcopy(self.ident);other['value']='09/27'
        with self.assertRaises(ValueError):self.store.ingest(other)
    def test_airport_scopes_do_not_merge(self):
        other=fragment(self.source,'runway pair','10/28',{'airport':'KBOS'},temporal={'kind':'baseline','start':'2024-09-05'})
        self.map([self.ident,other]);self.assertEqual(len(self.store.objects()),8)
    def test_conflicting_values_held(self):
        fs=[fragment(self.source,'length',v,{'airport':'KATL','direction':'10'},'FT',{'kind':'baseline','start':'2024-09-05'}) for v in [9000,9100]]
        ps=self.map([self.ident]+fs);self.assertEqual(sum('conflicting_source_values_or_editions' in p['issues'] for p in ps),2)
    def test_missing_unit_not_guessed(self):
        f=fragment(self.source,'length',9000,{'airport':'KATL','direction':'10'},temporal={'kind':'baseline','start':'2024-09-05'})
        ps=self.map([self.ident,f]);self.assertTrue(any('missing_unit' in p['issues'] for p in ps))
    def test_no_match_no_invention(self):
        f=fragment(self.source,'length',9000,{'airport':'KATL','direction':'11'},'FT',{'kind':'baseline','start':'2024-09-05'})
        ps=self.map([self.ident,f]);self.assertTrue(any('object_not_uniquely_identified' in p['issues'] for p in ps))
    def test_cancellation_means_unknown_not_open(self):
        ps=self.map([self.ident,self.make_notice(),self.make_notice('A0002/24','C','A0001/24','2409061020')]);events,review=build_events(ps)
        self.assertFalse(review)
        q=query(self.store.objects(),ps,events,'KATL|Runway|10/28','2024-09-06T10:25:00Z');self.assertEqual(q['status'],'UNKNOWN')
    def test_withdrawal_before_effective_start(self):
        ps=self.map([self.ident,self.make_notice(),self.make_notice('A0002/24','C','A0001/24','2409060200')]);events,_=build_events(ps)
        self.assertEqual(events[0]['intervals'],[])
    def test_replacement_explicit_reference(self):
        ps=self.map([self.ident,self.make_notice(),self.make_notice('A0002/24','R','A0001/24','2409060500','2409060600')]);events,review=build_events(ps)
        self.assertFalse(review)
        self.assertEqual(query(self.store.objects(),ps,events,'KATL|Runway|10/28','2024-09-06T07:00:00Z')['status'],'UNKNOWN')
    def test_ambiguous_notice_reference_not_chosen(self):
        ps=self.map([self.ident,self.make_notice(),self.make_notice(start='2409070330',end='2409071030'),self.make_notice('A0002/24','C','A0001/24','2409061020')]);_,review=build_events(ps)
        self.assertTrue(any('lifecycle_target_not_unique' in r['issues'] for r in review))
    def test_conditional_closure_not_simplified(self):
        ps=self.map([self.ident,self.make_notice(e='ATL RWY 10/28 CLSD EXC EMERG')]);events,_=build_events(ps)
        self.assertFalse(events);self.assertTrue(any('unsupported_operational_statement' in p['issues'] for p in ps))
    def test_estimated_end_held(self):
        ps=self.map([self.ident,self.make_notice(end='2409061030 EST')]);events,_=build_events(ps);self.assertFalse(events)
    def test_daily_schedule_overnight(self):
        result=intervals({'start':'2024-09-06T22:00:00Z','end':'2024-09-08T02:00:00Z','schedule':'DAILY 2300-0100'})
        self.assertEqual(len(result),2);self.assertEqual(dt(result[0][1]).day,7)
    def test_unknown_schedule_held(self):
        ps=self.map([self.ident,self.make_notice(d='EVERY TUE SR-SS')]);events,_=build_events(ps);self.assertFalse(events)
    def test_system_time_not_business_time(self):
        self.store.ingest(self.ident);self.assertEqual(self.store.fragments('2024-09-06T12:00:00Z'),[])
    def test_unresolved_replacement_not_activated(self):
        ps=self.map([self.ident,self.make_notice('A0002/24','R','A9999/24')]);events,review=build_events(ps)
        self.assertFalse(events);self.assertTrue(review)
    def test_invalid_daily_schedule_stops_event(self):
        ps=self.map([self.ident,self.make_notice(d='DAILY 2599-2800')]);events,review=build_events(ps)
        self.assertFalse(events);self.assertTrue(review)
    def test_baseline_date_remains_date(self):
        ps=self.map([self.ident]);self.assertEqual(ps[0]['temporal']['start'],'2024-09-05')
        self.assertNotIn('featureLifetime',ps[0])
    def test_whole_runway_expands_to_both_directions(self):
        ps=self.map([self.ident,self.make_notice()]);events,_=build_events(ps)
        self.assertEqual(set(events[0]['target_object_keys']),{'KATL|RunwayDirection|10','KATL|RunwayDirection|28'})

if __name__=='__main__':unittest.main()
