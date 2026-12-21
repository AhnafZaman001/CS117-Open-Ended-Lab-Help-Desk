# CS-117 Open-Ended Lab - Backup estimator
# Own feature: number of backup copies (storage and time are multiplied by the copies)
# Author: Muhammad Ahnaf (CMS 590228, BSCS-16 Section C)

MB_PER_GB = 1024          # 1 GB = 1024 MB


def ask_positive_int(prompt):
    """Keep asking until the user types a whole number greater than 0."""
    while True:
        text = input(prompt)
        try:
            value = int(text)
        except ValueError:
            print("  Please type a whole number, for example 5.")
            continue
        if value <= 0:
            print("  The number must be greater than 0.")
            continue
        return value


def ask_positive_float(prompt):
    """Keep asking until the user types a number greater than 0."""
    while True:
        text = input(prompt)
        try:
            value = float(text)
        except ValueError:
            print("  Please type a number, for example 12.5.")
            continue
        if value <= 0:
            print("  The number must be greater than 0.")
            continue
        return value


print("===== Lab Backup Estimator =====")
file_count = ask_positive_int("Number of files: ")

# Loop: add up the size of every file (zero and negative sizes are rejected)
total_mb = 0.0
for number in range(1, file_count + 1):
    size_mb = ask_positive_float("Size of file " + str(number) + " in MB: ")
    total_mb = total_mb + size_mb

storage_gb = ask_positive_float("Available storage in GB: ")
speed_mbps = ask_positive_float("Upload speed in Mbps: ")
copies = ask_positive_int("Number of backup copies: ")      # own feature

storage_mb = storage_gb * MB_PER_GB
total_gb = total_mb / MB_PER_GB
needed_mb = total_mb * copies              # every copy takes the same space
seconds = (needed_mb * 8) / speed_mbps     # MB x 8 = megabits, then divide by Mbps
minutes = seconds / 60

print()
print("----- Result -----")
print("Size of one copy:", round(total_mb, 2), "MB (", round(total_gb, 3), "GB )")
print("Backup copies:", copies)
print("Total to store:", round(needed_mb, 2), "MB")
print("Estimated time:", round(seconds, 2), "seconds (", round(minutes, 2), "minutes )")

if needed_mb <= storage_mb:
    print("The backup FITS. Space left:", round(storage_mb - needed_mb, 2), "MB")
else:
    print("The backup does NOT fit. It needs", round(needed_mb - storage_mb, 2), "MB more space.")
