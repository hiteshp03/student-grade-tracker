"""
queries.py
----------
All SQL-based analytics:
  - Average marks per student
  - Top 5 students overall
  - Subject-wise averages
  - Pass / Fail counts per subject  (pass >= 40)
  - Students who failed at least one subject
  - Department-wise performance
"""

from database import get_connection

PASS_MARK = 40


def get_student_averages():
    """Average marks per student across all subjects (excludes NULL marks)."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT
            s.student_id,
            s.name,
            s.department,
            ROUND(AVG(g.marks), 2)  AS average_marks,
            COUNT(g.grade_id)       AS subjects_appeared
        FROM students s
        JOIN grades g ON s.student_id = g.student_id
        WHERE g.marks IS NOT NULL
        GROUP BY s.student_id
        ORDER BY average_marks DESC
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_top_students(limit=5):
    """Top N students by average marks."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT
            s.name,
            s.department,
            ROUND(AVG(g.marks), 2) AS average_marks
        FROM students s
        JOIN grades g ON s.student_id = g.student_id
        WHERE g.marks IS NOT NULL
        GROUP BY s.student_id
        ORDER BY average_marks DESC
        LIMIT ?
    """, (limit,))
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_subject_averages():
    """Average marks per subject."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT
            sub.subject_name,
            ROUND(AVG(g.marks), 2)  AS average_marks,
            MIN(g.marks)            AS lowest_marks,
            MAX(g.marks)            AS highest_marks
        FROM subjects sub
        JOIN grades g ON sub.subject_id = g.subject_id
        WHERE g.marks IS NOT NULL
        GROUP BY sub.subject_id
        ORDER BY average_marks DESC
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_pass_fail_counts():
    """Pass/Fail count per subject."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(f"""
        SELECT
            sub.subject_name,
            SUM(CASE WHEN g.marks >= {PASS_MARK} THEN 1 ELSE 0 END) AS passed,
            SUM(CASE WHEN g.marks <  {PASS_MARK} THEN 1 ELSE 0 END) AS failed,
            COUNT(g.grade_id) AS total_appeared
        FROM subjects sub
        JOIN grades g ON sub.subject_id = g.subject_id
        WHERE g.marks IS NOT NULL
        GROUP BY sub.subject_id
        ORDER BY sub.subject_name
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_failed_students():
    """Students who failed (marks < 40) in at least one subject."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(f"""
        SELECT DISTINCT
            s.name,
            s.department,
            sub.subject_name,
            g.marks
        FROM students s
        JOIN grades   g   ON s.student_id  = g.student_id
        JOIN subjects sub ON g.subject_id  = sub.subject_id
        WHERE g.marks < {PASS_MARK}
        ORDER BY s.name
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_department_performance():
    """Average performance grouped by department."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT
            s.department,
            COUNT(DISTINCT s.student_id)   AS total_students,
            ROUND(AVG(g.marks), 2)         AS avg_marks
        FROM students s
        JOIN grades g ON s.student_id = g.student_id
        WHERE g.marks IS NOT NULL
        GROUP BY s.department
        ORDER BY avg_marks DESC
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows


def print_all_analytics():
    print("\n" + "="*60)
    print("          STUDENT GRADE ANALYTICS REPORT")
    print("="*60)

    # ── Student Averages ──────────────────────────────────
    print("\n📊 All Students — Average Marks:")
    print(f"  {'Name':<20} {'Department':<18} {'Avg Marks':<12} {'Subjects'}")
    print("  " + "-"*60)
    for r in get_student_averages():
        print(f"  {r['name']:<20} {r['department']:<18} {r['average_marks']:<12} {r['subjects_appeared']}")

    # ── Top 5 ─────────────────────────────────────────────
    print("\n🏆 Top 5 Students:")
    print(f"  {'Rank':<6} {'Name':<20} {'Department':<18} {'Avg Marks'}")
    print("  " + "-"*55)
    for i, r in enumerate(get_top_students(5), 1):
        print(f"  {i:<6} {r['name']:<20} {r['department']:<18} {r['average_marks']}")

    # ── Subject Averages ──────────────────────────────────
    print("\n📚 Subject-wise Performance:")
    print(f"  {'Subject':<25} {'Avg':<8} {'Min':<8} {'Max'}")
    print("  " + "-"*50)
    for r in get_subject_averages():
        print(f"  {r['subject_name']:<25} {r['average_marks']:<8} {r['lowest_marks']:<8} {r['highest_marks']}")

    # ── Pass / Fail ───────────────────────────────────────
    print("\n✅ Pass / Fail Count per Subject (Pass Mark: 40):")
    print(f"  {'Subject':<25} {'Passed':<8} {'Failed':<8} {'Total'}")
    print("  " + "-"*50)
    for r in get_pass_fail_counts():
        print(f"  {r['subject_name']:<25} {r['passed']:<8} {r['failed']:<8} {r['total_appeared']}")

    # ── Failed Students ───────────────────────────────────
    failed = get_failed_students()
    print(f"\n❌ Students Who Failed at Least One Subject ({len(failed)} records):")
    if failed:
        print(f"  {'Name':<20} {'Department':<18} {'Subject':<25} {'Marks'}")
        print("  " + "-"*70)
        for r in failed:
            print(f"  {r['name']:<20} {r['department']:<18} {r['subject_name']:<25} {r['marks']}")
    else:
        print("  ✅ No failures found.")

    # ── Department Performance ────────────────────────────
    print("\n🏫 Department-wise Average Performance:")
    print(f"  {'Department':<20} {'Students':<12} {'Avg Marks'}")
    print("  " + "-"*42)
    for r in get_department_performance():
        print(f"  {r['department']:<20} {r['total_students']:<12} {r['avg_marks']}")

    print("\n" + "="*60 + "\n")


if __name__ == "__main__":
    print_all_analytics()
