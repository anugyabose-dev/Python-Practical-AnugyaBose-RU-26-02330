# Name: Anugya Bose
# ERP: RU-26-02330
# Unit: 4
# Question: 4.1

import datetime

# ---------- step 1: create the sample log file (write mode) ----------
log_lines = [
    "2026-12-19 10:00:01 INFO Server started successfully",
    "2026-12-19 10:00:05 INFO User login successful",
    "2026-12-19 10:01:10 WARNING Disk space is low",
    "2026-12-19 10:02:15 ERROR Database connection failed",
    "2026-12-19 10:02:20 INFO Retrying database connection",
    "2026-12-19 10:03:00 INFO Database connection successful",
    "2026-12-19 10:04:30 WARNING Memory usage is high",
    "2026-12-19 10:05:12 INFO User logout successful",
    "2026-12-19 10:06:45 ERROR File not found",
    "2026-12-19 10:07:00 INFO User login successful",
    "2026-12-19 10:08:20 WARNING Slow response from server",
    "2026-12-19 10:09:35 INFO Backup completed successfully",
    "2026-12-19 10:10:10 ERROR Database connection failed",
    "2026-12-19 10:10:15 INFO Retrying database connection",
    "2026-12-19 10:11:00 INFO Database connection successful",
    "2026-12-19 10:12:40 WARNING Disk space is low",
    "2026-12-19 10:13:55 INFO User login successful",
    "2026-12-19 10:15:00 ERROR Server timeout",
    "2026-12-19 10:16:25 INFO Server restarted successfully",
    "2026-12-19 10:17:30 INFO User logout successful",
    "2026-12-19 10:18:45 WARNING Memory usage is high",
    "2026-12-19 10:20:00 INFO Server shutdown",
]

with open("server.log", "w") as f:
    for line in log_lines:
        f.write(line + "\n")
print("server.log created")

# ---------- step 2: read and analyse the file (read mode) ----------
total_lines = 0
total_words = 0
total_chars = 0
info = 0
warning = 0
error = 0
word_count = {}

with open("server.log", "r") as f:
    for line in f:
        total_lines = total_lines + 1
        total_chars = total_chars + len(line)
        parts = line.split()
        total_words = total_words + len(parts)

        # parts[0] = date, parts[1] = time, parts[2] = level, rest = message
        level = parts[2]
        if level == "INFO":
            info = info + 1
        elif level == "WARNING":
            warning = warning + 1
        elif level == "ERROR":
            error = error + 1

        for w in parts[3:]:
            w = w.lower()
            if w in word_count:
                word_count[w] = word_count[w] + 1
            else:
                word_count[w] = 1

# top 5 most frequent words
pairs = []
for w in word_count:
    pairs.append((word_count[w], w))
pairs.sort(reverse=True)
top5 = pairs[:5]

# ---------- step 3: write the report (write mode) ----------
with open("report.txt", "w") as f:
    f.write("========== LOG ANALYSIS REPORT ==========\n")
    f.write("Total lines      : " + str(total_lines) + "\n")
    f.write("Total words      : " + str(total_words) + "\n")
    f.write("Total characters : " + str(total_chars) + "\n")
    f.write("\nSeverity counts\n")
    f.write("INFO    : " + str(info) + "\n")
    f.write("WARNING : " + str(warning) + "\n")
    f.write("ERROR   : " + str(error) + "\n")
    f.write("\nTop 5 most frequent words (in messages)\n")
    for count, w in top5:
        f.write(w + " : " + str(count) + "\n")
print("report.txt created")

# ---------- step 4: append to audit log (append mode) ----------
now = datetime.datetime.now()
with open("audit.txt", "a") as f:
    f.write("Report generated on " + now.strftime("%d-%m-%Y %H:%M:%S") + "\n")
print("audit.txt updated")

# show the report on screen
with open("report.txt", "r") as f:
    print("\n" + f.read())