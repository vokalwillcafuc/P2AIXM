"""Fetch byte-pinned schema dependencies into the installed resource directory.

The public package includes metadata rather than redistributing dependencies
with separate redistribution terms.
"""
import sys,urllib.request,hashlib,zipfile,concurrent.futures,argparse,shutil
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from p2aixm.common import ROOT,read_json

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--cache-root',type=Path,help='Optional previously downloaded standards/aixm52 directory; hashes are still verified')
    parser.add_argument('--offline', action='store_true', help='Never contact a remote server, including as a fallback')
    args=parser.parse_args()
    base=ROOT/'standards/aixm52'
    def fetch(item):
        relative=item['path'].removeprefix('schemas/');path=base/relative
        if path.exists() and hashlib.sha256(path.read_bytes()).hexdigest()==item['sha256']:return relative
        cached=args.cache_root/relative if args.cache_root else None
        if cached and cached.is_file() and hashlib.sha256(cached.read_bytes()).hexdigest()==item['sha256']:
            path.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(cached,path);return relative
        if args.offline:raise FileNotFoundError('Missing or modified dependency: '+relative)
        url=item['url'].replace('http://','https://',1)
        data=urllib.request.urlopen(url,timeout=60).read()
        if hashlib.sha256(data).hexdigest()!=item['sha256']:raise ValueError('Dependency hash changed; explicit repinning required: '+url)
        path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(data);return relative
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        done=list(pool.map(fetch,read_json(base/'sources.json')))
    with zipfile.ZipFile(base/'aixm_5_2_0_xsd.zip') as archive:
        for info in archive.infolist():
            if not info.filename.endswith('.xsd'):continue
            target=(base/'aixm'/info.filename).resolve()
            if not target.is_relative_to((base/'aixm').resolve()):raise ValueError('Unsafe schema archive path')
            target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(archive.read(info))
    print({'verified_dependencies':len(done),'resource_root':str(ROOT)})
if __name__=='__main__':main()
