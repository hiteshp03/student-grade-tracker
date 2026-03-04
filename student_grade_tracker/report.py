"""
report.py
---------
Exports final analytics to a CSV report file.
"""

import csv
import os
from datetime import date
from queries import (
    get_student_averages,
    get_top_students,
    get_subject_averages,
    get_pass_fail_counts,
    get_failed_students,
    get_department_performance,
)

OUTPUT_DIR = "reports"


def ensure_output_dir():
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def export_student_averages():
    filename = os.path.join(OUTPUT_DIR, "student_averages.csv")
    rows = get_student_averages()
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Student ID", "Name", "Department", "Average Marks", "Subjects Appeared"])
        for r in rows:
            writer.writerow([r["student_id"], r["name"], r["department"],
                             r["average_marks"], r["subjects_appeared"]])
    print(f"  📄 Exported: {filename}")


def export_top_students():
    filename = os.path.join(OUTPUT_DIR, "top_students.csv")
    rows = get_top_students(5)
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Rank", "Name", "Department", "Average Marks"])
        for i, r in enumerate(rows, 1):
            writer.writerow([i, r["name"], r["department"], r["average_marks"]])
    print(f"  📄 Exported: {filename}")


def export_subject_averages():
    filename = os.path.join(OUTPUT_DIR, "subject_averages.csv")
    rows = get_subject_averages()
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Subject", "Average Marks", "Lowest Marks", "Highest Marks"])
        for r in rows:
            writer.writerow([r["subject_name"], r["average_marks"],
                             r["lowest_marks"], r["highest_marks"]])
    print(f"  📄 Exported: {filename}")


def export_pass_fail():
    filename = os.path.join(OUTPUT_DIR, "pass_fail_counts.csv")
    rows = get_pass_fail_counts()
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Subject", "Passed", "Failed", "Total Appeared"])
        for r in rows:
            writer.writerow([r["subject_name"], r["passed"], r["failed"], r["total_appeared"]])
    print(f"  📄 Exported: {filename}")


def export_failed_students():
    filename = os.path.join(OUTPUT_DIR, "failed_students.csv")
    rows = get_failed_students()
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Department", "Subject", "Marks"])
        for r in rows:
            writer.writerow([r["name"], r["department"], r["subject_name"], r["marks"]])
    print(f"  📄 Exported: {filename}")


def export_department_performance():
    filename = os.path.join(OUTPUT_DIR, "department_performance.csv")
    rows = get_department_performance()
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Department", "Total Students", "Average Marks"])
        for r in rows:
            writer.writerow([r["department"], r["total_students"], r["avg_marks"]])
    print(f"  📄 Exported: {filename}")


def export_all():
    ensure_output_dir()
    print(f"\n📦 Exporting all reports to /{OUTPUT_DIR}/  (Date: {date.today()})")
    export_student_averages()
    export_top_students()
    export_subject_averages()
    export_pass_fail()
    export_failed_students()
    export_department_performance()
    print("✅ All reports exported successfully.\n")


if __name__ == "__main__":
    export_all()
