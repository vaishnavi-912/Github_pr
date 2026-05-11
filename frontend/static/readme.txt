# Data Reconciliation Platform

Automated data reconciliation and validation platform built using Flask, FastAPI, and Pandas.

## Features

- Dynamic report comparison
- Column-level mismatch tracking
- Drill-down mismatch analysis
- Statistics dashboard
- JSON-driven backend processing
- Enterprise-style reconciliation workflow

## Tech Stack

- Python
- Flask
- FastAPI
- Pandas
- HTML
- CSS

## Architecture

Frontend (Flask UI)
↓
FastAPI Backend
↓
Comparison Engine
↓
JSON Data Source

## How to Run

### Install dependencies

pip install -r requirements.txt

### Start Backend

python -m uvicorn backend.main:app --reload

### Start Frontend

python frontend/app.py

## Screenshots

(Add screenshots here later)

## Future Enhancements

- SQL integration
- AWS S3 integration
- PySpark support
- Authentication
- Charts & analytics