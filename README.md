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
<img width="1851" height="373" alt="image" src="https://github.com/user-attachments/assets/1599397d-8b17-4529-b0c3-ad7eadce480a" />
<img width="1878" height="803" alt="image" src="https://github.com/user-attachments/assets/d554ab93-b7c3-4315-b93f-4e69ec809786" />
<img width="1875" height="247" alt="image" src="https://github.com/user-attachments/assets/de4bffbb-955d-416a-afa9-f9aa1a5af10f" />





## Future Enhancements

- SQL integration
- AWS S3 integration
- PySpark support
- Authentication
- Charts & analytics
