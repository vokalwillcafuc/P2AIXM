"""Shared, evidence-limited decisions. No inference from mere graph reachability."""
from .common import dt

def applies(objects,event,key):
    owner=event["object_key"]
    if key==owner:
        return True
    obj=objects.get(key,{})
    return (event.get("concept")=="runway.status"
            and objects.get(owner,{}).get("type")=="Runway"
            and obj.get("type")=="RunwayDirection"
            and obj.get("relations",{}).get("usedRunway")==owner
            and key in event.get("target_object_keys",[]))

def active_events(objects,events,key,instant):
    return [e for e in events if applies(objects,e,key)
            and any(dt(a)<=instant<dt(b) for a,b in e["intervals"])]

def resolve(objects,h,blocked=()):
    key=h.get("reference_key")
    typ=h.get("type")
    if key:
        return [key] if key in objects and key not in blocked and (not typ or objects[key]["type"]==typ) else []
    if not all(h.get(k) for k in ("type","scope","alias")):return []
    return sorted(k for k,o in objects.items() if k not in blocked and
             o["type"]==typ and o.get("scope")==h["scope"] and
             h["alias"] in (o.get("aliases") or []))

def annotate(plans,fs,trace=None):
    raw={f["id"]:f for f in fs}
    emitted={i for row in trace or [] for i in row.get("plan_ids",[])}
    for p in plans:
        f=raw[p["fragment_id"]]
        reasons=p.get("issues",[])
        if any("conflict" in s for s in reasons):verdict="CONFLICT"
        elif any("unsupported" in s or "not_supported" in s for s in reasons):verdict="UNSUPPORTED"
        elif p.get("state")=="pending" or reasons:verdict="PENDING_REVIEW"
        elif trace is None:verdict="PLANNED"
        elif p["plan_id"] not in emitted:verdict="SUPPORTING_EVIDENCE"
        elif p.get("nil_reason"):verdict="ENCODED_NIL"
        else:verdict="ENCODED_VALUE"
        p.update(decision=verdict,original_unit=f.get("unit"),original_value=f.get("value"),
          extraction_method=f.get("extraction_method"),normalised_unit=p.get("unit"),normalised_value=p.get("value"),
          related_features=p.get("target_object_keys") or ([p["reference_target"]] if p.get("reference_target") else []),
          evidence_references=[f["id"]],rule_references=[(p.get("target") or {}).get("rule")]+([p["conversion"]] if "conversion" in p else []))
    return plans

def as_known(objects,plans,key,valid_at,known_at):
    """Rebuild from already mapped plans visible by receipt. Fixed registry, no retrospective baseline correction."""
    from .engine import build_events,query
    visible=[p for p in plans if p.get('recorded_at') and dt(p['recorded_at'])<=dt(known_at)]
    events,review=build_events(visible)
    result=query(objects,visible,events,key,valid_at)
    return dict(result,known_at=known_at,review=review)

