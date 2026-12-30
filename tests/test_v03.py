"""Synthetic controls independent of private data."""
import unittest
from pathlib import Path
from p2aixm.decisions import applies,as_known,resolve
from p2aixm.engine import build_events,intervals,query
from p2aixm.area import checked_ring,parse
from p2aixm.common import dt
from p2aixm.catalog_flow import query_catalog

def t(h):return '2025-04-03T'+h+':00Z'
def assertion(k,kind='N',ref=None,start='03:00',received='02:00'):
    return dict(temporal=dict(kind='temporary' if kind!='C' else 'withdrawal',start=t(start),end=t('12:00'),notice_id=k,lifecycle=kind,reference=ref),source={},issues=[],state='accepted',object_key='r',target_object_keys=['d'],value='CLOSED',concept='runway.status',fragment_id=k,plan_id=k,recorded_at=t(received))

class State(unittest.TestCase):
    def setUp(self):
        self.o={'r':dict(type='Runway'),'d':dict(type='RunwayDirection',relations={'usedRunway':'r'}),'x':dict(type='RunwayDirection',relations={'usedRunway':'s'})}
        self.p=[assertion('1'),assertion('2','C','1','10:00','11:00')]
        self.e=build_events(self.p)[0]
    def test_direction_edges(self):
        for fn in [query,query_catalog]:
            for h,expect in [('02:59','UNKNOWN'),('03:00','CLOSED'),('09:59','CLOSED'),('10:00','UNKNOWN'),('12:00','UNKNOWN')]:
                self.assertEqual(fn(self.o,self.p,self.e,'d',t(h))['status'],expect)
    def test_wrong_parent_even_with_target(self):
        self.e[0]['target_object_keys'].append('x')
        self.assertFalse(applies(self.o,self.e[0],'x'))
    def test_unlisted_child(self):
        self.e[0]['target_object_keys']=[]
        self.assertFalse(applies(self.o,self.e[0],'d'))
    def test_no_implicit_component_effect(self):
        self.assertFalse(applies(self.o,dict(self.e[0],concept='navaid.status'),'d'))
    def test_late_cancel(self):
        for known,v in [('10:59','CLOSED'),('11:00','UNKNOWN')]:
            self.assertEqual(as_known(self.o,self.p,'d',t('10:30'),t(known))['status'],v)
    def test_early_receipt(self):
        self.assertEqual(as_known(self.o,self.p,'d',t('02:30'),t('02:15'))['status'],'UNKNOWN')
    def test_reordered_cancellation(self):
        self.assertEqual(build_events(self.p[::-1])[0],self.e)
    def test_parallel_assertion_survives(self):
        p=self.p+[assertion('3',start='09:00')]
        self.assertEqual(query(self.o,p,build_events(p)[0],'d',t('10:30'))['active_events'],['e_3'])
    def test_overlapping_disagreement(self):
        self.assertEqual(query(self.o,self.p,self.e+[dict(self.e[0],value='OTHER')],'d',t('05:00'))['status'],'CONFLICT')
    def test_replacement(self):
        p=[assertion('3','R','1','06:00','05:00'),self.p[0]]
        self.assertEqual(query(self.o,p,build_events(p)[0],'d',t('06:00'))['active_events'],['e_3'])
    def test_missing_target(self):
        e,r=build_events([self.p[1]])
        self.assertTrue(r and not e)
    def test_overnight_clipping(self):
        s=dict(start=t('01:00'),end=t('23:00'),schedule='DAILY 2200-0200')
        self.assertEqual([[dt(v).strftime('%H:%M') for v in a] for a in intervals(s)],[['01:00','02:00'],['22:00','23:00']])
    def test_reverse_time(self):
        with self.assertRaises(ValueError):intervals(dict(start=t('22:00'),end=t('04:00')))
    def test_missing_scope_no_guess(self):
        self.assertEqual(resolve({'r':dict(type='Runway',aliases=['A'],scope='Z')},dict(type='Runway',alias='A')),[])
    def test_malformed_ring(self):
        for p in [[[0,0],[1,0],[1,1],[0,1]],[[91,0],[1,0],[1,1],[91,0]],[[0,0]]*4]:
            with self.assertRaises(ValueError):checked_ring(p)
    def test_unverified_vertical_extent(self):
        with self.assertRaises(ValueError):parse('(A0001/25 NOTAMN\nA) ZZZZ\nB) 2504030500\nC) 2504030600\nE) ZZZ AIRSPACE R111 ACT SFC-FL100\nF) SFC\nG) FL200')


    @unittest.skipUnless((Path(__file__).resolve().parents[1]/'examples/extensions/navaid_fragments.json').is_file(),'historical ILS sources excluded')
    def test_ils_paths_resolve_uniquely(self):
        import tempfile
        from p2aixm.common import ROOT
        from p2aixm.store import Store
        from p2aixm.adapters import load_records
        from p2aixm.engine import Mapper
        from p2aixm.encoding import compile_xml,NS
        with tempfile.TemporaryDirectory() as td:
            st=Store(Path(td)/'input.db')
            try:
                for f in load_records(ROOT/'examples/extensions/navaid_fragments.json',{}):st.ingest(f)
                ps=Mapper(st).map(st.fragments())
                root,trace=compile_xml(st.objects(),ps,build_events(ps)[0])
                self.assertEqual(len([x for x in trace if 'NavaidComponent' in x['xml_node']]),4)
                for x in trace:self.assertEqual(len(root.xpath(x['xml_node'],namespaces=NS)),1)
            finally:st.close()
