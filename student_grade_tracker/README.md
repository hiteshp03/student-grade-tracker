# 🎓 Student Grade Tracker & Report System

A beginner-friendly Python + SQL project built to demonstrate:
- Database design and SQL queries
- Data validation (missing values, duplicates)
- Analytics using pure SQL (JOINs, GROUP BY, subqueries)
- CSV report generation with Python
- Clean, modular code structure

---

## 📁 Project Structure

```
student_grade_tracker/
│
├── main.py          ← Run this to execute the full pipeline
├── database.py      ← Creates SQLite DB and all tables
├── seed_data.py     ← Inserts sample students, subjects, grades
├── validation.py    ← Data quality checks (nulls, duplicates)
├── queries.py       ← All SQL analytics queries
├── report.py        ← Exports results to CSV files
├── grades.db        ← SQLite database (auto-created on run)
│
└── reports/         ← Auto-created folder with output CSVs
    ├── student_averages.csv
    ├── top_students.csv
    ├── subject_averages.csv
    ├── pass_fail_counts.csv
    ├── failed_students.csv
    └── department_performance.csv
```

---

## ▶️ How to Run

### 1. Make sure Python is installed
```bash
python --version   # should be 3.7+
```

### 2. No extra libraries needed — only built-in Python!
```bash
# sqlite3, csv, os are all part of Python standard library
```

### 3. Run the full pipeline
```bash
cd student_grade_tracker
python main.py
```

Or run individual steps:
```bash
python database.py    # setup only
python seed_data.py   # insert data
python validation.py  # data checks
python queries.py     # analytics
python report.py      # export CSVs
```

---

## 🗃️ Database Schema

```
students
  student_id  INTEGER  PK
  name        TEXT
  department  TEXT
  email       TEXT (UNIQUE)

subjects
  subject_id    INTEGER  PK
  subject_name  TEXT
  max_marks     INTEGER

grades
  grade_id    INTEGER  PK
  student_id  INTEGER  FK → students
  subject_id  INTEGER  FK → subjects
  marks       INTEGER  (nullable — for validation testing)
  exam_date   TEXT
```

---

## 📊 What It Does

| Feature | Description |
|---|---|
| Data Validation | Finds NULL marks, duplicate entries, students with no grades |
| Student Analytics | Average marks per student, top 5 performers |
| Subject Analytics | Average, min, max marks per subject |
| Pass/Fail Report | Count of pass/fail per subject (pass mark = 40) |
| Department Report | Average performance by department |
| CSV Export | All reports saved to `/reports` folder |

---

## 💡 Skills Demonstrated

- `CREATE TABLE`, `INSERT`, `SELECT`, `JOIN`, `GROUP BY`, `HAVING`, `WHERE`
- Foreign key relationships
- Python `sqlite3` module
- Data validation logic in SQL
- File handling (`csv` module)
- Modular Python code across multiple files

---

## 📌 Resume Line

> *"Built a Student Grade Tracker system using Python and SQLite. Designed a 3-table relational schema, wrote SQL queries for joins, aggregations, and data validation (missing values, duplicates). Exported automated CSV reports. Managed codebase using Git."*
