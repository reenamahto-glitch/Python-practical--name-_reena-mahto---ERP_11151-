# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 4 | Question: 4.1
from datetime import datetime

# 1. create server.log (write mode)
lines = []
levels = ["INFO", "WARNING", "ERROR"]
for i in range(1, 21):
    level = levels[i % 3]
    lines.append("2026-12-19 10:" + str(i).zfill(2) + ":00 " + level + " Server message number " + str(i))

with open("server.log", "w") as f:
    for line in lines:
        f.write(line + "\n")

# 2. read and count (read mode)
total_lines = total_words = total_chars = 0
info = warning = error = 0
word_count = {}

with open("server.log", "r") as f:
    for line in f:
        total_lines += 1
        total_chars += len(line)
        words = line.split()
        total_words += len(words)
        if "INFO" in words:
            info += 1
        elif "WARNING" in words:
            warning += 1
        elif "ERROR" in words:
            error += 1
        for w in words:
            word_count[w] = word_count.get(w, 0) + 1

top5 = sorted(word_count.items(), key=lambda x: x[1], reverse=True)[:5]

# 3. write report.txt
with open("report.txt", "w") as r:
    r.write("Lines: " + str(total_lines) + "\n")
    r.write("Words: " + str(total_words) + "\n")
    r.write("Characters: " + str(total_chars) + "\n")
    r.write("INFO: " + str(info) + " WARNING: " + str(warning) + " ERROR: " + str(error) + "\n")
    r.write("Top 5 words:\n")
    for word, cnt in top5:
        r.write(word + " -> " + str(cnt) + "\n")

# 4. append to audit.txt (append mode)
with open("audit.txt", "a") as a:
    a.write("Report generated at " + str(datetime.now()) + "\n")

print(open("report.txt").read())
