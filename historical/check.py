"""Recount published historical summaries with Python's standard library."""
import csv
import re
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
FEATURES = {
    "D1": ("Runway 10/28", "Direction 10", "Direction 28"),
    "D2": ("R-4201B",),
    "D3": ("HFW service",),
}
POINTS = {"D1": 9, "D2": 8, "D3": 7}
STATUS = {"D1": "CLOSED", "D2": "ACTIVE", "D3": "UNSERVICEABLE"}
TRACE_COUNTS = {"D1": 16, "D2": 10, "D3": 19}


def require(test, message):
    if not test:
        raise ValueError(message)


def read(name):
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def stamp(value):
    return datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ")


def check_conditions(rows):
    order = (
        "none AIP diagram closure cancellation full without_baseline without_notice "
        "full notice_only no_notice without_levels without_time conflicting_reference "
        "no_components no_direction identity_conflict"
    ).split()
    require(len(rows) == len(order), "Table 7 row count")
    full = {}
    windows = {}
    for i, row in enumerate(rows, 1):
        label = f"Table 7 row {i}"
        case = row["case_id"]
        expected_case = "D1" if i <= 5 else "D2" if i in (6, 7, 8, 12, 13, 14) else "D3"
        design = "constructed" if i >= 12 else "full" if i in (1, 6, 9) else "subset"
        require(case == expected_case and int(row["table_row"]) == i, label)
        require(row["condition_id"] == order[i - 1] and row["design"] == design, label)
        require(int(row["input_fragments"]) > 0 and int(row["pending_items"]) >= 0, label)
        has_xml = row["xml_generated"] == "yes"
        require(row["xml_generated"] in {"yes", "no"}, label)
        require(row["xsd_valid"] == ("yes" if has_xml else ""), label)
        require((int(row["xml_paths"]) > 0) == has_xml, label)
        event = int(row["generated_events"])
        require(event == int(i in (1, 2, 5, 6, 9)), label)
        if event:
            start, end = stamp(row["start_utc"]), stamp(row["end_utc"])
            require(has_xml and start < end, label)
            windows[i] = start, end
        else:
            require(not row["start_utc"] and not row["end_utc"], label)
        if design == "full":
            full[case] = windows[i]
            require(int(row["xml_paths"]) == TRACE_COUNTS[case], label)
    require(windows[1] == windows[2], "Closure changed without the AIP entries")
    require(windows[5][0] == windows[1][0] and
            (windows[5][1] - windows[1][1]).total_seconds() == 600, "Closure cancellation")
    return full


def check_times(rows, windows):
    observed = defaultdict(set)
    for row in rows:
        case, name = row["case_id"], row["feature"]
        at = stamp(row["time_utc"])
        require(name in FEATURES[case] and at not in observed[name], f"{name} at {at}")
        observed[name].add(at)
        start, end = windows[case]
        expected = STATUS[case] if start <= at < end else "UNKNOWN"
        require(expected == row["expected"] == row["query"] == row["xml"] and
                row["archived_passed"] == "yes", f"State mismatch for {name} at {at}")
    for case, names in FEATURES.items():
        for name in names:
            require(len(observed[name]) == POINTS[case], f"Time count for {name}")
            require(set(windows[case]) <= observed[name], f"Missing boundary for {name}")
    require(all(observed[n] == observed["Runway 10/28"] for n in FEATURES["D1"]),
            "Runway and direction times differ")


def check_paths(rows):
    seen = set()
    plans = defaultdict(set)
    for row in rows:
        case, path = row["case_id"], row["xml_path"]
        refs = row["plan_refs"].split()
        require((case, path) not in seen and path.startswith("/m:AIXMBasicMessage/m:hasMember"),
                f"Duplicate or invalid path for {case}")
        seen.add((case, path))
        require(refs and all(re.fullmatch(case + r"-P[0-9]{2}", ref) for ref in refs),
                f"Plan references for {path}")
        plans[case].update(refs)
        require(row["archived_passed"] == "yes", f"Archived trace failure for {path}")
        if case == "D3" and "/a:operationalStatus" in path:
            require("/a:Navaid/" in path and "/a:NavaidOperationalStatus/" in path,
                    "Only the HFW service status is in scope")
    counts = Counter(case for case, path in seen)
    require(counts == TRACE_COUNTS, "Trace counts per case")
    require({case: len(refs) for case, refs in plans.items()} == {"D1": 6, "D2": 8, "D3": 3},
            "Distinct plan references per case")


def main():
    conditions = read("conditions.csv")
    times = read("feature_times.csv")
    paths = read("paths.csv")
    windows = check_conditions(conditions)
    check_times(times, windows)
    check_paths(paths)
    designs = Counter(row["design"] for row in conditions)
    print("Archived results only. No original inputs or XML were processed.")
    print(f"Table 7 conditions = {len(conditions)} ({designs['full']} full, "
          f"{designs['subset']} subsets, {designs['constructed']} constructed)")
    print(f"Agreement at selected feature-time pairs = {len(times)}/{len(times)}")
    print(f"Archived XML path checks passed = {len(paths)}/{len(paths)}")


if __name__ == "__main__":
    main()
