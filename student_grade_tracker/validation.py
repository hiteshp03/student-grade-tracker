"""
validation.py
-------------
Data quality checks:
  - Find missing (NULL) marks
  - Find duplicate grade entries
  - Find students with no grades at all
"""

from database import get_connection


def check_missing_marks():
    """Returns all grade records where marks are NULL."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            g.grade_id,
            s.name        AS student_name,
            sub.subject_name,
            g.exam_date
        FROM grades g
        JOIN students s   ON g.student_id  = s.student_id
        JOIN subjects sub ON g.subject_id  = sub.subject_id
        WHERE g.marks IS NULL
        ORDER BY s.name
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows


def check_duplicate_grades():
    """Returns duplicate entries — same student, same subject, same date, same marks."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            student_id,
            subject_id,
            marks,
            exam_date,
            COUNT(*) AS occurrences
        FROM grades
        GROUP BY student_id, subject_id, marks, exam_date
        HAVING COUNT(*) > 1
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows


def check_students_without_grades():
    """Returns students who have no grade records at all."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT s.student_id, s.name, s.department
        FROM students s
        LEFT JOIN grades g ON s.student_id = g.student_id
        WHERE g.grade_id IS NULL
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows


def run_all_checks():
    print("\n" + "="*55)
    print("       DATA QUALITY VALIDATION REPORT")
    print("="*55)

    # ── Missing Marks ─────────────────────────────────────
    missing = check_missing_marks()
    print(f"\n🔍 Missing Marks ({len(missing)} found):")
    if missing:
        print(f"  {'Grade ID':<10} {'Student':<20} {'Subject':<25} {'Date'}")
        print("  " + "-"*70)
        for row in missing:
            print(f"  {row['grade_id']:<10} {row['student_name']:<20} {row['subject_name']:<25} {row['exam_date']}")
    else:
        print("  ✅ No missing marks found.")

    # ── Duplicates ────────────────────────────────────────
    duplicates = check_duplicate_grades()
    print(f"\n🔍 Duplicate Grade Entries ({len(duplicates)} found):")
    if duplicates:
        print(f"  {'Student ID':<12} {'Subject ID':<12} {'Marks':<8} {'Date':<15} {'Count'}")
        print("  " + "-"*60)
        for row in duplicates:
            print(f"  {row['student_id']:<12} {row['subject_id']:<12} {row['marks']:<8} {row['exam_date']:<15} {row['occurrences']}")
    else:
        print("  ✅ No duplicates found.")

    # ── Students Without Grades ───────────────────────────
    no_grades = check_students_without_grades()
    print(f"\n🔍 Students Without Any Grades ({len(no_grades)} found):")
    if no_grades:
        for row in no_grades:
            print(f"  - {row['name']} ({row['department']})")
    else:
        print("  ✅ All students have grade records.")

    print("\n" + "="*55 + "\n")


if __name__ == "__main__":
    run_all_checks()
