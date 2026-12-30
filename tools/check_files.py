"""Verify this distribution's tracked bytes, including fixtures. No network access."""
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    files = set()
    for line in (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        target = (ROOT / name).resolve()
        if not target.is_relative_to(ROOT) or target in files:
            raise ValueError("Unsafe or duplicate manifest path")
        if not target.is_file() or hashlib.sha256(target.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Missing or changed file: {name}")
        files.add(target)
    if not files:
        raise ValueError("Empty manifest")
    print(f"Matched {len(files)} files against SHA256SUMS.")


if __name__ == "__main__":
    main()
