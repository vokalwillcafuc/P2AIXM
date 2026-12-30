"""Portable, GPU-free command line entry point."""
import argparse,json
from pathlib import Path
from .common import ROOT
from .catalog_flow import run_manifest

def main():
    p=argparse.ArgumentParser(description='P2AIXM bounded research converter')
    p.add_argument('--manifest',type=Path,default=ROOT/'examples/public/manifest.json')
    p.add_argument('--output',type=Path,default=Path.cwd()/'p2aixm-results')
    args=p.parse_args();r=run_manifest(args.manifest,args.output)
    print(json.dumps({k:r[k] for k in ['input_fragments','registered_objects','encoded_objects','pending_items','generated_xml','all_executed_checks_passed']}))
    return 0 if r['all_executed_checks_passed'] else 1
if __name__=='__main__':raise SystemExit(main())
