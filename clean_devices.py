"""Task 2: clean devices_raw.csv -> devices_clean.csv and load it into devices.db.

Cleaning decisions are explained in report.md (section 3).
"""
import csv
import os
import sqlite3

RAW = "devices_raw.csv"
CLEAN = "devices_clean.csv"
DB = "devices.db"

clean_rows = []
seen_ids = set()

with open(RAW, newline="") as f:
    for row in csv.DictReader(f):
        # 1. spaces: remove spaces around every value
        device_id = row["device_id"].strip()
        device_type = row["device_type"].strip()
        status = row["status"].strip()
        assigned_to = row["assigned_to"].strip()

        # 2. capital letters: one style (Title Case) for type and status
        device_type = device_type.title()
        status = status.title()

        # 3. repeated ID: keep the first record for an ID, skip later copies
        if device_id in seen_ids:
            print("Skipped repeated ID:", device_id, "(", device_type, repr(status), ")")
            continue
        seen_ids.add(device_id)

        # 4. missing value: a status that is still empty becomes "Unknown"
        if status == "":
            status = "Unknown"

        clean_rows.append([device_id, device_type, status, assigned_to])

with open(CLEAN, "w", newline="") as f:
    writer = csv.writer(f, lineterminator="\n")
    writer.writerow(["device_id", "device_type", "status", "assigned_to"])
    writer.writerows(clean_rows)
print("Wrote", len(clean_rows), "rows to", CLEAN)

# Import into a NEW SQLite database
if os.path.exists(DB):
    os.remove(DB)
con = sqlite3.connect(DB)
con.execute(
    """CREATE TABLE devices (
           device_id   TEXT PRIMARY KEY,
           device_type TEXT NOT NULL,
           status      TEXT NOT NULL,
           assigned_to TEXT NOT NULL
       )"""
)
con.executemany("INSERT INTO devices VALUES (?, ?, ?, ?)", clean_rows)
con.commit()
print("Rows in devices table:", con.execute("SELECT COUNT(*) FROM devices").fetchone()[0])
con.close()
