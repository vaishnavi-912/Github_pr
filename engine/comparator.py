import json
import os
import pandas as pd
from collections import defaultdict


def load_json_data(report_name):
    path = os.path.join("json_files", f"{report_name}.json")

    with open(path) as f:
        return json.load(f)


def load_primary_key(report_name):
    with open("report_config.json") as f:
        config = json.load(f)

    return config["reports_config"][report_name]["primary_key"]


def normalize_value(val):
    if val is None:
        return None

    return str(val).strip().lower()


def compare_report_data(report_name):

    data = load_json_data(report_name)

    pk = load_primary_key(report_name)

    source = data["sample_source"]
    dest = data["sample_dest"]

    source_df = pd.DataFrame(source)
    dest_df = pd.DataFrame(dest)

    source_map = {
        row[pk]: row for _, row in source_df.iterrows()
    }

    dest_map = {
        row[pk]: row for _, row in dest_df.iterrows()
    }

    source_ids = set(source_map.keys())
    dest_ids = set(dest_map.keys())

    common_ids = source_ids.intersection(dest_ids)

    fully_passed = 0
    total_failed = 0

    column_stats = defaultdict(list)

    detailed_mismatches = defaultdict(list)

    failed_records = []

    for id_ in common_ids:

        s_row = source_map[id_]
        d_row = dest_map[id_]

        mismatch_found = False

        for col in source_df.columns:

            if col == pk:
                continue

            s_val = normalize_value(s_row[col])
            d_val = normalize_value(d_row[col])

            if s_val != d_val:

                mismatch_found = True

                column_stats[col].append(id_)

                detailed_mismatches[col].append({
                    "primary_key": id_,
                    "source": s_row[col],
                    "destination": d_row[col],
                    "group_number": len(detailed_mismatches[col]) + 1
                })

        if mismatch_found:
            total_failed += 1
        else:
            fully_passed += 1

    os.makedirs("output", exist_ok=True)

    with open(f"output/{report_name}_detailed_mismatches.json", "w") as f:
        json.dump(detailed_mismatches, f, indent=2)

    return {
        "total_records_in_source": len(source_ids),
        "total_records_in_dest": len(dest_ids),
        "common_ids": len(common_ids),
        "fully_passed": fully_passed,
        "total_failed": total_failed,
        "missing_in_source": len(dest_ids - source_ids),
        "missing_in_dest": len(source_ids - dest_ids),
        "column_stats": {
            col: {
                "ui_mismatch_count": len(vals)
            }
            for col, vals in column_stats.items()
        }
    }