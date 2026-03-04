"""
database.py
-----------
Creates the SQLite database and all tables.
Run this file first to set up the project.
"""

import sqlite3
import os

DB_NAME = "grades.db"


def get_connection():
    """Returns a connection to the SQLite database."""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # allows column access by name
    return conn


def create_tables():
    """Creates students, subjects, and grades tables."""
    conn = get_connection()
    cursor = conn.cursor()

    # --- Students Table ---
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            student_id   INTEGER PRIMARY KEY AUTOINCREMENT,
            name         TEXT NOT NULL,
            department   TEXT NOT NULL,
            email        TEXT UNIQUE
        )
    """)

    # --- Subjects Table ---
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subjects (
            subject_id   INTEGER PRIMARY KEY AUTOINCREMENT,
            subject_name TEXT NOT NULL,
            max_marks    INTEGER DEFAULT 100
        )
    """)

    # --- Grades Table ---
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS grades (
            grade_id    INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id  INTEGER NOT NULL,
            subject_id  INTEGER NOT NULL,
            marks       INTEGER,
            exam_date   TEXT,
            FOREIGN KEY (student_id) REFERENCES students(student_id),
            FOREIGN KEY (subject_id) REFERENCES subjects(subject_id)
        )
    """)

    conn.commit()
    conn.close()
    print("✅ Tables created successfully.")


def drop_tables():
    """Drops all tables — useful for resetting the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS grades")
    cursor.execute("DROP TABLE IF EXISTS students")
    cursor.execute("DROP TABLE IF EXISTS subjects")
    conn.commit()
    conn.close()
    print("🗑️  All tables dropped.")


if __name__ == "__main__":
    if os.path.exists(DB_NAME):
        os.remove(DB_NAME)
        print(f"🔄 Old database removed.")
    create_tables()
