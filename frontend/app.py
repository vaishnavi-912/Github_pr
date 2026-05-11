from flask import Flask, render_template, request
import requests
import os
import json

app = Flask(__name__)

API_URL = "http://localhost:8000"

# AUTO LOAD REPORTS
REPORTS_DIR = "json_files"

REPORTS = [
    file.replace(".json", "")
    for file in os.listdir(REPORTS_DIR)
    if file.endswith(".json")
]

# CACHE RESULTS
LAST_RESULTS = {}


# =========================
# HOME PAGE
# =========================
@app.route("/", methods=["GET", "POST"])
def index():

    result = None
    selected = None

    if request.method == "POST":

        selected = request.form["report"]

        response = requests.get(
            f"{API_URL}/run-report",
            params={"report_name": selected}
        )

        result = response.json()

        # CACHE RESULT
        LAST_RESULTS[selected] = result

    return render_template(
        "index.html",
        reports=REPORTS,
        result=result,
        selected=selected
    )


# =========================
# STATS PAGE
# =========================
@app.route("/stats/<report>")
def stats(report):

    result = LAST_RESULTS.get(report)

    if not result:
        return "No statistics found. Run comparison first."

    return render_template(
        "stats.html",
        result=result,
        selected=report
    )


# =========================
# DETAILS PAGE
# =========================
@app.route("/details")
def details():

    report = request.args.get("report")
    detail_type = request.args.get("type")

    path = f"output/{report}_detailed_mismatches.json"

    if not os.path.exists(path):
        return "Mismatch file not found"

    with open(path) as f:
        data = json.load(f)

    records = []

    # FLATTEN ALL COLUMN RECORDS
    for col, vals in data.items():

        for row in vals:

            row["column"] = col
            records.append(row)

    return render_template(
        "details.html",
        records=records,
        detail_type=detail_type,
        report=report
    )


# =========================
# COLUMN DETAILS
# =========================
@app.route("/column-details")
def column_details():

    report = request.args.get("report")
    column = request.args.get("column")

    response = requests.get(
        f"{API_URL}/column-details",
        params={
            "report_name": report,
            "column": column
        }
    )

    data = response.json()

    return render_template(
        "column_details.html",
        records=data["records"],
        column=data["column"],
        report=report
    )


if __name__ == "__main__":
    app.run(debug=True)