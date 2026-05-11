from fastapi import FastAPI, Query
from engine.comparator import compare_report_data
import json

app = FastAPI()


@app.get("/run-report")
def run_report(report_name: str = Query(...)):

    result = compare_report_data(report_name)

    return {
        "source": result["total_records_in_source"],
        "dest": result["total_records_in_dest"],
        "common": result["common_ids"],
        "passed": result["fully_passed"],
        "failed": result["total_failed"],
        "missing_source": result["missing_in_source"],
        "missing_dest": result["missing_in_dest"],
        "column_mismatches": {
            col: stats["ui_mismatch_count"]
            for col, stats in result["column_stats"].items()
        }
    }


@app.get("/column-details")
def column_details(
    report_name: str = Query(...),
    column: str = Query(...)
):

    path = f"output/{report_name}_detailed_mismatches.json"

    with open(path) as f:
        data = json.load(f)

    return {
        "column": column,
        "records": data.get(column, [])
    }