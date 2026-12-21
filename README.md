# Campus Computer Lab Help Desk

CS-117 Introduction to ICT - Open-Ended Lab (Class 2K26-CS16)
Author: Muhammad Ahnaf (CMS 590228, BSCS-16 Section C)

A small help desk solution for a university computer lab. It has three parts:

1. a one-page help desk web page (students see how to report a problem),
2. cleaned device records in a SQLite database with three useful queries,
3. a Python backup estimator for lab staff.

All data in this repository is fictional. No real passwords or personal records are used.

## Files

| File | What it is |
|---|---|
| `index.html`, `style.css` | Help desk web page and its stylesheet (Task 1) |
| `devices_raw.csv` | Messy starter data (unchanged) |
| `clean_devices.py` | Script that cleans the raw data and builds the database (Task 2) |
| `devices_clean.csv` | Cleaned data |
| `devices.db` | SQLite database with a `devices` table |
| `queries.sql` | Three SQL queries for lab staff |
| `backup_estimator.py` | Backup size / time estimator with a backup-copies option (Task 3) |
| `test_backup_estimator.py` | Three test cases with hand-predicted results |
| `report.md` | Report: design, evidence, cleaning decisions, tests, cloud plan, problem faced |
| `DIAGNOSIS_PLAN.md` | Optional challenge: page does not open on a classmate's computer |
| `evidence/` | Real Chrome DevTools Network screenshots (200 and 404) |

## How to run

Requires Python 3 only.

```
# Task 1 - help desk page
python -m http.server 8000
# then open http://localhost:8000

# Task 2 - rebuild the clean CSV and the database
python clean_devices.py

# Task 3 - backup estimator and its tests
python backup_estimator.py
python test_backup_estimator.py
```

To run the SQL queries, open `devices.db` in DB Browser for SQLite and paste the queries from `queries.sql` (or run them with Python's `sqlite3` module).

## Git workflow

The estimator's "number of backup copies" feature was developed on the branch `feature/backup-copies` and merged with a Pull Request.
