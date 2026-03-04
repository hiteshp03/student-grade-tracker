"""
seed_data.py
------------
Inserts sample students, subjects, and grades into the database.
Includes intentional dirty data (nulls, duplicates) for validation practice.
"""

from database import get_connection

# ── Sample Students ──────────────────────────────────────────────────────────
STUDENTS = [
    ("Hitesh Patil",  "Computer Science", "aarav@example.com"),
    ("Virat Kohli",   "IT",               "priya@example.com"),
    ("Rohit Sharma",   "Data Science",     "rohit@example.com"),
    ("Sneha Patil",   "Computer Science", "sneha@example.com"),
    ("Karan Joshi",   "IT",               "karan@example.com"),
]

# ── Sample Subjects ───────────────────────────────────────────────────────────
SUBJECTS = [
    ("Python Programming",  100),
    ("Database Management", 100),
    ("Data Structures",     100),
]

# ── Sample Grades (student_id, subject_id, marks, exam_date) ─────────────────
# Some marks are None (missing) and one is a duplicate — for validation testing
GRADES = [
    # Aarav
    (1, 1, 88, "2024-11-10"), (1, 2, 75, "2024-11-11"), (1, 3, 92, "2024-11-12"),
    # Priya
    (2, 1, 70, "2024-11-10"), (2, 2, None, "2024-11-11"), (2, 3, 60, "2024-11-12"),
    # Rohit
    (3, 1, 55, "2024-11-10"), (3, 2, 48, "2024-11-11"), (3, 3, 35, "2024-11-12"),
    # Sneha
    (4, 1, 95, "2024-11-10"), (4, 2, 88, "2024-11-11"), (4, 3, 91, "2024-11-12"),
    # Karan
    (5, 1, 40, "2024-11-10"), (5, 2, 55, "2024-11-11"), (5, 3, None, "2024-11-12"),
    # ── Intentional duplicate for validation testing ──
    (1, 1, 88, "2024-11-10"),
]


def seed():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.executemany(
        "INSERT INTO students (name, department, email) VALUES (?, ?, ?)", STUDENTS
    )
    cursor.executemany(
        "INSERT INTO subjects (subject_name, max_marks) VALUES (?, ?)", SUBJECTS
    )
    cursor.executemany(
        "INSERT INTO grades (student_id, subject_id, marks, exam_date) VALUES (?, ?, ?, ?)",
        GRADES,
    )

    conn.commit()
    conn.close()
    print(f"✅ Seeded {len(STUDENTS)} students, {len(SUBJECTS)} subjects, {len(GRADES)} grade records.")


if __name__ == "__main__":
    seed()
