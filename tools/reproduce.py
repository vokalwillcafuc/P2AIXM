"""Run deterministic public checks from the repository root after schema setup."""
import argparse
import json
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from p2aixm.common import now, write_json
from p2aixm.catalog_flow import run_manifest
from evaluate_reference import evaluate

OUTPUTS = ROOT / "outputs"


def invoke(script):
    subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "tools" / script)],
                   cwd=ROOT, check=True)


def table8(report):
    """Count selected XML readbacks. Each item belongs to the full denominator once."""
    rows = [c for c in report["checks"] if c["expected_outcome"] == "encoded"]
    nils = [c for c in rows if c["is_nil"]]
    vertical = [c for c in rows if c["path"].split("/")[-1] in {"lowerLimit", "upperLimit"}
                and c["expected"] in {"GND", "UNL"}]

    def score(records):
        return [sum(bool(c["passed"]) for c in records), len(records)]

    return {
        "source_features": report["source_features_total"],
        "selected_features": len({c["object"] for c in rows}),
        "feature_types": len({c["type"] for c in rows}),
        "items": score(rows),
        "references": score([c for c in rows if c["reference"]]),
        "explicit_nil": score(nils),
        "nil_reasons": dict(Counter(c["nil_reason"] or "unstated" for c in nils)),
        "symbolic_vertical_limits": score(vertical),
        "vertical_values": dict(Counter(c["expected"] for c in vertical)),
        "xsd_datasets": [report["xsd_passed"], report["attempted_datasets"]],
    }


def expanded():
    fixture = ROOT / "examples" / "expanded"
    output = OUTPUTS / "extended"
    run_manifest(fixture / "manifest.json", output)
    run = evaluate(output, fixture / "reference_expected.json")
    result = table8(run)
    write_json(output / "table8.json", result)
    print(json.dumps(result, indent=2))
    expected = json.loads((ROOT / "benchmarks" / "table8.json").read_text(encoding="utf-8"))
    if result != expected or not run["all_passed"]:
        raise ValueError("DONLON results differ from the archived counts")


def main():
    tasks = {"A2": expanded, "ABC": lambda: invoke("run_experiments.py"),
             "A3": lambda: invoke("association.py")}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", choices=list(tasks))
    args = parser.parse_args()
    if os.environ.get("P2AIXM_HOME") and Path(os.environ["P2AIXM_HOME"]).resolve() != ROOT:
        parser.error("Unset P2AIXM_HOME to use the data in this checkout.")
    report = []
    path = OUTPUTS / "verification" / ((args.only or "reproduction") + ".json")
    for name, fn in tasks.items():
        if args.only and name != args.only:
            continue
        row = {"stage": name, "start": now(), "status": "failed"}
        report.append(row)
        try:
            fn()
            row["status"] = "completed"
        finally:
            row["end"] = now()
            write_json(path, report)
    print("Completed", ", ".join(row["stage"] for row in report))


if __name__ == "__main__":
    main()
