# CS-117 Open-Ended Lab - Campus Computer Lab Help Desk: Report

Muhammad Ahnaf | CMS 590228 | BSCS-16 Section C | all data is fictional

## 1. Design and why I chose it

I kept every part as small as possible, because "a simple solution that works is better than a large one that does not".

- **Web page:** one `index.html` plus one `style.css`. Plain HTML/CSS needs no tools and runs with `python -m http.server 8000`. It has a title, a short description and four numbered steps for reporting a problem (device ID on the sticker, describe the problem, tell the lab engineer or send the lab e-mail, do not repair it yourself).
- **Data:** a Python script (`clean_devices.py`) cleans the CSV and loads it into SQLite. A script is repeatable: if the raw file changes, I rerun it instead of editing by hand. SQLite is one file and needs no server.
- **Program:** `backup_estimator.py` uses small input functions with `while` loops to reject bad input, a `for` loop to add file sizes, and an `if` to decide whether the backup fits. My own feature is **number of backup copies** (storage and time are multiplied by the copies, which is what a lab really needs when it keeps more than one copy).
- **Git:** the feature was built on its own branch and merged with a Pull Request.

## 2. 200 and 404 requests (Chrome DevTools, Network panel)

![200 requests](evidence/task1_200_request.png)

`localhost` (the page) and `style.css` both returned **200**. The browser also asked for `favicon.ico` by itself, which does not exist, so that returned 404.

![404 request](evidence/task1_404_request.png)

I caused a 404 on purpose by opening `http://localhost:8000/report-form.html`, a file that does not exist.

**Why a 404 does not mean the server is down:** the 404 reply itself came *from* the server. A server that is down gives no reply at all (connection refused or timeout). 404 means "I am running, but I have no file at that address". The same server returned 200 for `index.html` a moment earlier.

## 3. Data cleaning decisions and query results

| Problem in `devices_raw.csv` | Decision | Why |
|---|---|---|
| Spaces (` desktop `) | Strip spaces from every value | Spaces make `"desktop"` and `" desktop "` count as different values in SQL |
| Capital letters (`LAPTOP`, `active`, `printer`) | Convert type and status to Title Case (`Laptop`, `Active`) | One style so `WHERE status = 'Active'` and `GROUP BY` work |
| Repeated ID `D203` | Keep the first record, skip the second | `device_id` must be unique (it is the primary key); the first copy has complete data |
| Missing status (second `D203`) | The missing value was in the repeated row, so removing the duplicate also removed it. The script would still use `Unknown` for any empty status | Do not guess a status; the complete first record says `Repair` |

Result: `devices_clean.csv` has 6 rows (D201-D206), imported into table `devices` in `devices.db`.

| Query (full SQL in `queries.sql`) | Result |
|---|---|
| Q1. Which devices need repair? | D203 Printer (Lab A); D206 Desktop (Bilal) |
| Q2. How many devices of each type? | Desktop 2, Laptop 2, Printer 1, Router 1 |
| Q3. Which working laptops/desktops are assigned to a person? | D201 Laptop (Ali); D202 Desktop (Sara); D204 Laptop (Hina) |

## 4. Program test cases

Predictions were calculated by hand first (they are written in `test_backup_estimator.py`); then the tests were run (`evidence/test_output.txt`).

| Test | Input | Predicted | Actual |
|---|---|---|---|
| Normal | 3 files: 100, 250, 150 MB; 2 GB; 80 Mbps; 2 copies | Total 1000 MB; time 1000 x 8 / 80 = 100 s (1.67 min); fits, 1048 MB left | Same - PASS |
| Invalid input | File size typed as `0`, `-5`, `abc`, then `100` | "greater than 0" twice, "type a number" once, then continues; 2 files, 300 MB, 1 GB, 50 Mbps gives 48.0 s | Same - PASS |
| Does not fit | 1 file of 3000 MB; 2 GB; 100 Mbps; 1 copy | 2048 MB < 3000 MB, needs 952 MB more; time 240 s | Same - PASS |

## 5. Cloud and virtual machine plan

| Item | Where | Reason |
|---|---|---|
| Live device records (`devices.db` being edited), lab user files, any passwords | **Local** (lab server / lab PC) | Staff need it even if the internet is down; secrets should not leave the lab |
| Backup copy of `devices_clean.csv`, `queries.sql`, report | **Cloud** | Protects against a lost or broken lab PC; easy to restore |
| Linux practice (testing `sqlite3`, `git`, `python -m http.server`) | **Virtual machine** (VirtualBox on a lab PC, or a cloud VM) | A safe sandbox: if something breaks, delete or restore the VM; the real records are not at risk |

**Service models of hosted services:** Google Drive (backup storage) = **SaaS**; GitHub (code and report hosting) = **SaaS**; a cloud virtual machine (for example an Ubuntu VM on AWS EC2 or Azure) = **IaaS**. (VirtualBox on a local PC is not a hosted service.)

**Share one fictional file view-only, then remove access.** I created a fictional Google Doc ("CS117 Help Desk - fictional share test", it contains only a made-up device D999) in my university Drive. In Share, I changed General access from **Restricted** to **Anyone with the link - Viewer**, so anyone with the link could read it but not edit it. Then I removed the access by setting General access back to **Restricted** (Drive showed "Access updated"). Now only I, the owner, can open it.

| Risk | One way to reduce it |
|---|---|
| Over-sharing: a file left open to anyone with the link | Share view-only with named people only, remove access when finished, check the Share dialog |
| Cloud account stolen or service outage | Turn on two-factor authentication and keep the local copy too |
| A VM left running or with open ports (or real data placed in it) | Use fictional data only, enable the firewall, take a snapshot before experiments, delete the VM when finished |

## 6. One problem I faced

**Problem:** the Network panel showed an extra 404 for `favicon.ico` that I had not caused, which could be confused with my deliberate 404.
**Solution:** I read the Initiator/Name columns: the browser requests `/favicon.ico` automatically for every site, and my page has no icon. My deliberate 404 is `report-form.html`.
**Improvement:** add a small `favicon.ico` (or `<link rel="icon">`) so the page makes no accidental 404. I would also add a real report form, and a check in the estimator that file sizes are not unrealistically huge.

## Optional challenge

See `DIAGNOSIS_PLAN.md`.
