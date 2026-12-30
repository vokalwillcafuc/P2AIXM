import copy,tempfile,unittest
from pathlib import Path
from p2aixm.common import ROOT,read_json
from p2aixm.adapters import load_records,parse_notam
from p2aixm.store import Store
from p2aixm.engine import Mapper,build_events
from p2aixm.encoding import compile_xml,NS,q,official_schema,E
from p2aixm.validation import validate_xml

@unittest.skipUnless((ROOT/'examples/runway/manifest.json').exists(), 'Private real-case assets are not distributed in the public package')
class EncodingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory();cls.store=Store(Path(cls.temp.name)/'registry.sqlite')
        example=ROOT/'examples/runway';manifest=read_json(example/'manifest.json');fs=[]
        for item in manifest['inputs']:fs+=load_records(example/item['path'],item['profile'])
        for row in read_json(example/manifest['notam_database'])['records']:fs.append(parse_notam(row['record'],row['source']))
        for f in fs:cls.store.ingest(f)
        cls.plans=Mapper(cls.store).map(cls.store.fragments());cls.events,_=build_events(cls.plans)
        cls.root,cls.trace=compile_xml(cls.store.objects(),cls.plans,cls.events);cls.xsd=official_schema()
    @classmethod
    def tearDownClass(cls):cls.store.close();cls.temp.cleanup()
    def test_real_example_xsd(self):self.assertTrue(self.xsd.validate(self.root),str(self.xsd.error_log))
    def test_closed_is_on_both_directions(self):
        directions=self.root.xpath('//a:RunwayDirection[a:timeSlice/*/a:availability/*/a:operationalStatus="CLOSED"]',namespaces=NS)
        self.assertEqual(len(directions),2)
        self.assertFalse(self.root.xpath('//a:Runway/a:timeSlice/*/a:availability',namespaces=NS))
    def test_invalid_numeric_encoding_rejected(self):
        tree=copy.deepcopy(self.root);tree.find('.//a:nominalLength',NS).text='not-a-distance'
        self.assertFalse(self.xsd.validate(tree))
    def test_dangling_reference_detected(self):
        tree=copy.deepcopy(self.root);tree.find('.//a:usedRunway',NS).set(q('x','href'),'#missing')
        result=validate_xml(tree)
        self.assertFalse(next(c['passed'] for c in result['executed'] if c['check']=='local_reference_resolution_and_types'))
    def test_missing_units_not_encoded(self):
        self.assertFalse(self.root.xpath('//a:RunwayDeclaredDistance',namespaces=NS))
    def test_lifetime_and_normal_not_fabricated(self):
        self.assertFalse(self.root.xpath('//a:featureLifetime|//a:operationalStatus[text()="NORMAL"]',namespaces=NS))
    def test_trace_has_source_plan_ids(self):
        known={p['plan_id'] for p in self.plans}
        self.assertTrue(all(t['plan_ids'] and set(t['plan_ids'])<=known for t in self.trace))

if __name__=='__main__':unittest.main()
