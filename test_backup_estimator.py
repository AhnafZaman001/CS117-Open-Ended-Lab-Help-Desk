"""Test cases for backup_estimator.py.

The PREDICTED values were worked out by hand BEFORE running the program.
Run:  python test_backup_estimator.py
"""
import subprocess
import sys

PROGRAM = "backup_estimator.py"


def run(answers):
    """Run the program, typing the given answers, and return everything it printed."""
    result = subprocess.run(
        [sys.executable, PROGRAM],
        input="\n".join(answers) + "\n",
        capture_output=True,
        text=True,
        timeout=10,
    )
    return result.stdout


def check(name, output, expected_parts):
    ok = True
    print("=" * 60)
    print(name)
    for part in expected_parts:
        found = part in output
        ok = ok and found
        print("  [%s] expects: %s" % ("PASS" if found else "FAIL", part))
    return ok


results = []

# Test 1 - normal case ------------------------------------------------------
# Input: 3 files (100, 250, 150 MB), 2 GB storage, 80 Mbps, 2 copies
# Predicted by hand: one copy = 500 MB; two copies = 1000 MB;
#   time = 1000 x 8 / 80 = 100 seconds (1.67 minutes);
#   storage = 2 x 1024 = 2048 MB, so it fits with 1048 MB left.
out = run(["3", "100", "250", "150", "2", "80", "2"])
results.append(check("Test 1: normal case", out, [
    "Total to store: 1000.0 MB",
    "Estimated time: 100.0 seconds ( 1.67 minutes )",
    "The backup FITS. Space left: 1048.0 MB",
]))

# Test 2 - invalid input ----------------------------------------------------
# Input for file 1: 0, then -5, then abc, then a valid 100.
# Predicted by hand: "must be greater than 0" appears twice (0 and -5),
#   "Please type a number" appears once (abc), then the program continues
#   normally: 2 files (100 + 200 = 300 MB), 1 GB, 50 Mbps, 1 copy -> 48.0 s.
out = run(["2", "0", "-5", "abc", "100", "200", "1", "50", "1"])
results.append(check("Test 2: invalid input (0, -5, abc)", out, [
    "The number must be greater than 0.",
    "Please type a number, for example 12.5.",
    "Estimated time: 48.0 seconds",
]) and out.count("The number must be greater than 0.") == 2
   and out.count("Please type a number") == 1)

# Test 3 - backup does not fit ----------------------------------------------
# Input: 1 file of 3000 MB, 2 GB storage, 100 Mbps, 1 copy.
# Predicted by hand: storage 2048 MB < 3000 MB, so NOT fit, needs 952 MB more;
#   time = 3000 x 8 / 100 = 240 seconds.
out = run(["1", "3000", "2", "100", "1"])
results.append(check("Test 3: backup does not fit", out, [
    "The backup does NOT fit. It needs 952.0 MB more space.",
    "Estimated time: 240.0 seconds",
]))

print("=" * 60)
print("RESULT: %d of %d tests passed" % (sum(results), len(results)))
sys.exit(0 if all(results) else 1)
