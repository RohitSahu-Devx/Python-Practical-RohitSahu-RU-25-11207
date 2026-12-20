# Name: Rohit Sahu | Roll No: RU-25-11207 | Unit: 4 | Question: 4.1
"""Create and analyze a server log; write report and audit timestamp."""

from collections import Counter
from datetime import datetime
from pathlib import Path
import re

BASE = Path(__file__).resolve().parent
LOG_FILE = BASE / "server.log"
REPORT_FILE = BASE / "report.txt"
AUDIT_FILE = BASE / "audit.txt"


def create_sample_log():
    levels = ["INFO", "WARNING", "ERROR"]
    messages = [
        "User login successful", "Database connection established",
        "Disk space running low", "Failed authentication attempt",
        "Backup completed successfully", "Network timeout detected",
        "Application service restarted", "Invalid request received",
        "Cache refreshed successfully", "Payment processing failed",
    ]
    with LOG_FILE.open("w", encoding="utf-8") as file:
        for i in range(25):
            timestamp = f"2026-12-{(i % 20) + 1:02d} {8 + (i % 10):02d}:{(i * 3) % 60:02d}:00"
            level = levels[i % len(levels)]
            file.write(f"{timestamp} {level} {messages[i % len(messages)]}\n")


def analyze_log():
    with LOG_FILE.open("r", encoding="utf-8") as file:
        lines = file.readlines()

    severity = Counter()
    words = Counter()
    char_count = 0
    for line in lines:
        char_count += len(line)
        match = re.search(r"\b(INFO|WARNING|ERROR)\b", line)
        if match:
            severity[match.group(1)] += 1
        words.update(re.findall(r"[A-Za-z]+", line.lower()))

    report = [
        "SERVER LOG ANALYSIS REPORT",
        "=" * 30,
        f"Total lines: {len(lines)}",
        f"Total words: {sum(words.values())}",
        f"Total characters: {char_count}",
        "",
        "Severity counts:",
    ]
    for level in ("INFO", "WARNING", "ERROR"):
        report.append(f"{level}: {severity[level]}")
    report.extend(["", "Top 5 frequent words:"])
    report.extend(f"{word}: {count}" for word, count in words.most_common(5))

    with REPORT_FILE.open("w", encoding="utf-8") as file:
        file.write("\n".join(report) + "\n")

    with AUDIT_FILE.open("a", encoding="utf-8") as file:
        file.write(f"Executed at {datetime.now().isoformat(timespec='seconds')}\n")

    print("\n".join(report))
    print(f"\nSaved: {REPORT_FILE.name} and {AUDIT_FILE.name}")


if __name__ == "__main__":
    create_sample_log()
    analyze_log()
