"""Reproduce A/B/C separately; absence of private cases is explicitly skipped."""
import sys,json,unittest,io,csv
import tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from p2aixm.common import ROOT,write_json,read_json,now
from p2aixm.catalog_flow import run_manifest
from evaluate_reference import evaluate

class RecordingResult(unittest.TextTestResult):
    def __init__(self,*args,**kwargs):super().__init__(*args,**kwargs);self.records=[]
    def addSuccess(self,test):super().addSuccess(test);self.records.append({'test':test.id(),'status':'passed'})
    def addFailure(self,test,err):super().addFailure(test,err);self.records.append({'test':test.id(),'status':'failed','detail':self._exc_info_to_string(err,test)})
    def addError(self,test,err):super().addError(test,err);self.records.append({'test':test.id(),'status':'error','detail':self._exc_info_to_string(err,test)})
    def addSkip(self,test,reason):super().addSkip(test,reason);self.records.append({'test':test.id(),'status':'skipped','reason':reason})

def main():
    output=ROOT/'outputs/v03';output.mkdir(parents=True,exist_ok=True)
    run_manifest(ROOT/'examples/public/manifest.json',output/'reference')
    a=evaluate(output/'reference')
    log=io.StringIO();suite=unittest.defaultTestLoader.discover(str(ROOT/'tests'))
    tests=unittest.TextTestRunner(stream=log,verbosity=2,resultclass=RecordingResult).run(suite)
    (output/'test_log.txt').write_text(log.getvalue(),encoding='utf-8')
    # Declared injected-fault cases, distinct from invariance and real-source tests.
    faults=['missing_unit_pending','conflict_holds_both','missing_baseline_not_invented','wrong_relation_type_held',
      'missing_reference_held','bad_enum_held','ambiguous_alias_held','bad_interval_pending','unknown_baseline_time_held',
      'permanent_change_not_silently_temporary','source_mismatch_pending','registry_conflict_does_not_merge']
    fault_results=[r for r in tests.records if any(r['test'].endswith('test_'+x) for x in faults)]
    clean=['duplicate_is_idempotent','order_invariance','equivalent_unit_conversion','split_and_grouped_records','same_alias_different_airport']
    clean_results=[r for r in tests.records if any(r['test'].endswith('test_'+x) for x in clean)]
    from test_catalog import fixture
    from p2aixm.catalog_flow import execute
    reg,fs=fixture()
    with tempfile.TemporaryDirectory() as tmp:
        execute(reg,fs,Path(tmp));control_plans=read_json(Path(tmp)/'mapping_plans.json')
    false_alarms=sum(p['state']!='accepted' for p in control_plans)
    b={'experiment':'B_synthetic_properties_and_faults','tests':tests.records,
       'passed':sum(x['status']=='passed' for x in tests.records),'total':len(tests.records),
       'skipped':sum(x['status']=='skipped' for x in tests.records),
       'fault_cases_detected':sum(x['status']=='passed' for x in fault_results),'fault_cases_total':len(faults),
       'fault_cases_not_confirmed':sum(x['status']!='passed' for x in fault_results)+len(faults)-len(fault_results),
       'clean_invariance_cases_passed':sum(x['status']=='passed' for x in clean_results),'clean_invariance_cases_total':len(clean),
       'false_alarm_count':false_alarms,'negative_control_fragments':len(control_plans),
       'false_alarm_note':'Pending/rejected valid synthetic control fragments; not operational false-positive rate.',
       'all_passed':tests.wasSuccessful() and false_alarms==0,'interpretation':'Test-case outcomes; not operational accuracy'}
    write_json(output/'experiment_B.json',b)
    c={'experiment':'C_real_source_reproduction','status':'skipped',
       'reason':'Historical inputs are excluded. See historical/ for archived summaries.','all_passed':None}
    write_json(output/'experiment_C.json',c)
    all_ok=a['all_passed'] and b['all_passed'] and c['all_passed'] is not False
    summary={'executed_at':now(),'A':{k:v for k,v in a.items() if k not in ['checks','predeclared_absent_or_repeated_paths']},
      'B':{k:v for k,v in b.items() if k!='tests'},'C':{k:v for k,v in c.items() if k!='runs'},'all_executed_checks_passed':all_ok,
      'unimplemented':['Full Digital NOTAM','Complete geometry and topology','PERMDELTA and corrections','All-product automatic extraction','Independent operational semantic accuracy']}
    write_json(output/'summary.json',summary)
    with (output/'paper_results.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f);w.writerow(['experiment','metric','numerator','denominator','interpretation'])
        for metric in ['encoded_reference_facts','expected_pending','relations']:
            w.writerow(['A',metric,a[metric]['passed'],a[metric]['total'],'official fictitious scoped reference'])
        w.writerow(['A','generated XML',a['generated_xml'],a['attempted_datasets'],'dataset count'])
        w.writerow(['A','XSD pass',a['xsd_passed'],a['generated_xml'],'generated datasets'])
        w.writerow(['B','injected fault cases detected',b['fault_cases_detected'],b['fault_cases_total'],'synthetic cases'])
        w.writerow(['B','invariance controls',b['clean_invariance_cases_passed'],b['clean_invariance_cases_total'],'synthetic cases'])
        w.writerow(['B','false alarms on valid controls',b['false_alarm_count'],b['negative_control_fragments'],'synthetic input fragments'])
        w.writerow(['C','generated scenarios',c.get('generated_scenarios','not run'),c.get('distinct_scenarios','not run'),'selected real historical sources'])
        w.writerow(['C','XSD pass',c.get('xsd_passed','not run'),c.get('generated_scenarios','not run'),'actual generated real-case XML'])
    print(json.dumps({'A':a['all_passed'],'B_passed':b['passed'],'B_total':b['total'],'C':c['status'],'all_passed':all_ok}))
    return all_ok
if __name__=='__main__':raise SystemExit(0 if main() else 1)
