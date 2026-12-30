"""Optional proposal adapters. A proposal cannot bypass catalog validation."""
from typing import Protocol
from .common import digest

class ProposalProvider(Protocol):
    mode: str
    def propose(self,request:dict)->dict: ...

class OfflineProvider:
    mode='not_connected'
    def propose(self,request):return {'mode':self.mode,'selected_concept':None,'request_hash':digest(request)}

class StubProvider:
    mode='test_stub'
    def __init__(self,concept=None):self.concept=concept
    def propose(self,request):return {'mode':self.mode,'selected_concept':self.concept,'request_hash':digest(request)}

class CachedProvider:
    mode='cached_recorded_response'
    def __init__(self,records):self.records=records
    def propose(self,request):
        record=self.records.get(digest(request))
        return {'mode':self.mode,'selected_concept':record.get('selected_concept') if record else None,
                'original_receipt':record,'request_hash':digest(request)}

def check_proposal(request,response,allow_stub=False):
    if response.get('request_hash')!=digest(request):return False
    if response.get('mode')=='test_stub' and not allow_stub:return False
    if response.get('mode') not in ['actual_local_model','human_confirmed','cached_recorded_response','test_stub']:return False
    return response.get('selected_concept') in {c['concept'] for c in request['candidates']}
