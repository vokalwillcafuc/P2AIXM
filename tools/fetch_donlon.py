"""Optional download of the frozen fictitious upstream reference and its licence."""
import argparse
import hashlib
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache-root", type=Path, help="Directory holding Donlon_ALL_Baseline.xml and DONLON_LICENSE")
    args = p.parse_args()
    manifest = ROOT / "examples/public/source_manifest.json"
    meta = json.loads(manifest.read_text(encoding="utf-8"))
    base = ROOT / "materials/reference"
    base.mkdir(parents=True, exist_ok=True)
    for name, key, digest in [("Donlon_ALL_Baseline.xml", "url", "sha256"),
                              ("DONLON_LICENSE", "license_url", "license_sha256")]:
        target = base / name
        if target.is_file() and hashlib.sha256(target.read_bytes()).hexdigest() == meta[digest]:
            continue
        if args.cache_root:
            content = (args.cache_root / name).read_bytes()
        else:
            if not meta[key].startswith("https://raw.githubusercontent.com/aixm/Donlon_2025/"):
                raise ValueError("Unexpected upstream location")
            with urllib.request.urlopen(meta[key], timeout=60) as response:
                content = response.read()
        if hashlib.sha256(content).hexdigest() != meta[digest]:
            raise ValueError(f"Unexpected SHA-256 for {name}")
        target.write_bytes(content)
    (base / "provenance.json").write_bytes(manifest.read_bytes())
    print("Verified upstream reference and licence for", meta["commit"])


if __name__ == "__main__":
    main()
