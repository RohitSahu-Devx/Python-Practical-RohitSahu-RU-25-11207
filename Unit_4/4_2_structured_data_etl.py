# Name: Rohit Sahu | Roll No: RU-25-11207 | Unit: 4 | Question: 4.2
"""CSV input, summary statistics and export to JSON, XML and HTML."""

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from pathlib import Path
from html import escape

BASE = Path(__file__).resolve().parent
CSV_FILE = BASE / "students.csv"
JSON_FILE = BASE / "students_cleaned.json"
XML_FILE = BASE / "students_cleaned.xml"
HTML_FILE = BASE / "students_report.html"

SAMPLE_ROWS = [
    ["ID", "Name", "Branch", "Score", "Status"],
    ["101", "Aarav", "CSE", "88", "Pass"],
    ["102", "Diya", "ECE", "76", "Pass"],
    ["103", "Kabir", "CSE", "92", "Pass"],
    ["104", "Meera", "IT", "67", "Pass"],
    ["105", "Ishaan", "ECE", "54", "Pass"],
    ["106", "Anaya", "IT", "39", "Fail"],
    ["107", "Rohan", "CSE", "81", "Pass"],
    ["108", "Sara", "ECE", "73", "Pass"],
    ["109", "Vivaan", "IT", "95", "Pass"],
    ["110", "Aditi", "CSE", "61", "Pass"],
]


def main():
    with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
        csv.writer(file).writerows(SAMPLE_ROWS)

    with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        records = list(reader)

    for row in records:
        row["Score"] = float(row["Score"])
    threshold = 60
    cleaned = [row for row in records if row["Score"] >= threshold]

    groups = {}
    for row in records:
        groups.setdefault(row["Branch"], []).append(row["Score"])

    print("--- SUMMARY STATISTICS BY BRANCH ---")
    for branch, scores in sorted(groups.items()):
        print(f"{branch}: count={len(scores)}, mean={statistics.mean(scores):.2f}, "
              f"min={min(scores):.0f}, max={max(scores):.0f}")

    with JSON_FILE.open("w", encoding="utf-8") as file:
        json.dump(cleaned, file, indent=4)

    root = ET.Element("Students")
    for row in cleaned:
        student = ET.SubElement(root, "Student")
        for key, value in row.items():
            ET.SubElement(student, key).text = str(value)
    ET.indent(root, space="  ")
    ET.ElementTree(root).write(XML_FILE, encoding="utf-8", xml_declaration=True)

    headers = ["ID", "Name", "Branch", "Score", "Status"]
    html = ["<!DOCTYPE html><html><head><meta charset='utf-8'><title>Student Report</title>",
            "<style>body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:80%}",
            "th,td{border:1px solid #777;padding:9px;text-align:left}th{background:#dce8f5}",
            "tr:nth-child(even){background:#f3f6fa}</style></head><body>",
            "<h1>Student Performance Report</h1>",
            f"<p>Threshold: score ≥ {threshold}; qualifying students: {len(cleaned)}</p><table><tr>"]
    html.extend(f"<th>{escape(h)}</th>" for h in headers)
    html.append("</tr>")
    for row in cleaned:
        html.append("<tr>" + "".join(f"<td>{escape(str(row[h]))}</td>" for h in headers) + "</tr>")
    html.append("</table></body></html>")
    HTML_FILE.write_text("\n".join(html), encoding="utf-8")

    print(f"\nRecords read: {len(records)}")
    print(f"Records meeting threshold ({threshold}): {len(cleaned)}")
    print("Created:", CSV_FILE.name, JSON_FILE.name, XML_FILE.name, HTML_FILE.name)


if __name__ == "__main__":
    main()
