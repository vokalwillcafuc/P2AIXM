"""Recompute review counts and verify the flat, GitHub-readable exports (standard library)."""
import argparse
import csv
import io
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "review"
DIRECT = "Direct aeronautical information studies"
INPUTS = ("AIP documents", "Aeronautical charts", "NOTAMs", "Survey and sensor observations",
          "Structured aeronautical data", "Other source documents")
FAMILIES = ("Recognition and classification", "Fields and structure", "Features and relationships",
            "Spatial and temporal state", "Exchange and verification", "Application and display")
MODES = ("Quantitative evaluation", "Worked example")


def check(condition, message):
    if not condition:
        raise ValueError(message)


def table(rows):
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    for row in rows:
        clean = {k: " | ".join(v) if isinstance(v, list) else v for k, v in row.items()}
        for cell in clean.values():
            check(not str(cell).lstrip().startswith(("=", "+", "-", "@")), "Unsafe CSV cell")
        writer.writerow(clean)
    return buffer.getvalue()


def calculate(data, focus):
    check(data["schema_version"] == 1, "Unrecognised evidence schema")
    sources, tasks, other = (data[k] for k in ("sources", "tasks", "supporting_records"))
    for rows, prefix in [(sources, "S"), (tasks, "T"), (other, "U")]:
        ids = [r["id"] for r in rows]
        check(sorted(ids) == [f"{prefix}{i:03}" for i in range(1, len(ids) + 1)],
              f"Duplicate or missing {prefix} identifiers")
    check(len(sources) == len({r["ref_key"] for r in sources}), "Duplicate manuscript key")
    source = {s["id"]: s for s in sources}
    direct = {s["id"] for s in sources if s["role"] == DIRECT}
    check({r["source_id"] for r in tasks} == direct, "Direct coverage mismatch")
    check({r["source_id"] for r in other} == set(source) - direct, "Supporting coverage mismatch")
    check(len(focus) == len(direct) and {r["source_id"] for r in focus} == direct,
          "One primary focus per direct study required")
    counts = Counter(r["source_id"] for r in tasks + other)
    check(all(counts[s] == source[s]["record_count"] for s in source), "Record count mismatch")
    check(all(r.get("locator") for r in tasks + other), "Missing evidence locator")

    families, inputs, groups = defaultdict(set), defaultdict(set), defaultdict(list)
    study_cell, mode = defaultdict(set), Counter()
    for t in tasks:
        s, f, m = t["source_id"], t["family"], t["evaluation"]
        check(f in FAMILIES and m in MODES, t["id"])
        check(t["inputs"] and set(t["inputs"]) <= set(INPUTS), t["id"])
        families[s].add(f)
        mode[f, m] += 1
        for product in t["inputs"]:
            inputs[s].add(product)
            study_cell[product, f].add(s)

    exchange = {s for s in direct if FAMILIES[4] in families[s]}
    fields = {s for s in direct if FAMILIES[1] in families[s]}
    check(exchange == {s for s in source if source[s]["exchange_group"]}, "Exchange groups")
    for s in sorted(exchange):
        groups[source[s]["exchange_group"]].append(s)
    # Count each study once per cell. Row totals are unions, not sums of cells.
    matrix = [{"input": p, "distinct_studies": sum(p in x for x in inputs.values()),
               **{f: len(study_cell[p, f]) for f in FAMILIES}} for p in INPUTS]
    by_mode = [{"output_family": f, **{m: mode[f, m] for m in MODES},
                "tasks": sum(mode[f, m] for m in MODES)} for f in FAMILIES]
    overlap = sorted(exchange & fields)
    coverage = [{"source_id": s, "ref_key": source[s]["ref_key"],
                 **{f: int(f in families[s]) for f in FAMILIES},
                 "exchange_group": source[s]["exchange_group"]} for s in sorted(direct)]
    results = {
        "sources": len(sources), "records": len(tasks) + len(other),
        "sources_by_role": Counter(s["role"] for s in sources),
        "records_by_role": Counter(source[t["source_id"]]["role"] for t in tasks + other),
        "direct_studies": len(direct), "direct_tasks": len(tasks), "supporting_records": len(other),
        "figure_3_primary_focus": Counter(r["primary_focus"] for r in focus),
        "figure_4_studies": matrix, "figure_4_tasks": by_mode,
        "input_memberships": sum(map(len, inputs.values())),
        "two_input_studies": sum(len(p) == 2 for p in inputs.values()),
        "evaluation_totals": Counter(t["evaluation"] for t in tasks),
        "single_family_studies": sum(len(x) == 1 for x in families.values()),
        "multiple_family_studies": sum(len(x) > 1 for x in families.values()),
        "exchange_studies": len(exchange), "exchange_groups": dict(groups),
        "exchange_and_fields_studies": overlap,
        "overlap_task_ids": [t["id"] for t in tasks if t["source_id"] in overlap
                             and t["family"] in (FAMILIES[1], FAMILIES[4])],
    }
    exports = {"sources": sources, "direct_tasks": tasks, "supporting_records": other,
               "study_coverage": coverage, "figure4_studies": matrix, "figure4_tasks": by_mode}
    return results, exports


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true", help="Replace derived summaries and CSV exports")
    args = ap.parse_args()
    with (ROOT / "primary_focus.csv").open(encoding="utf-8-sig", newline="") as stream:
        focus = list(csv.DictReader(stream))
    summary, exports = calculate(json.loads((ROOT / "evidence.json").read_text(encoding="utf-8")), focus)
    files = {"counts.json": json.dumps(summary, ensure_ascii=False, indent=2) + "\n"}
    files.update({f"tables/{key}.csv": table(rows) for key, rows in exports.items()})
    for name, body in files.items():
        target = ROOT / name
        if args.write:
            target.parent.mkdir(exist_ok=True)
            target.write_text(body, encoding="utf-8", newline="\n")
        else:
            check(target.read_text(encoding="utf-8") == body, f"Recount differs from {target.name}")
    print(files["counts.json"], end="")
    print("Updated derived files." if args.write else "All exported counts and rows agree.")


if __name__ == "__main__":
    main()
