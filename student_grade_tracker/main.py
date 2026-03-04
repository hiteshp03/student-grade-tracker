"""
main.py
-------
Entry point — runs the full pipeline in order:
  1. Setup database & tables
  2. Seed sample data
  3. Run data validation checks
  4. Run analytics queries
  5. Export CSV reports
"""

import os
from database import create_tables
from seed_data import seed
from validation import run_all_checks
from queries import print_all_analytics
from report import export_all


def main():
    print("\n" + "🎓 " * 20)
    print("   STUDENT GRADE TRACKER — FULL PIPELINE")
    print("🎓 " * 20)

    # Step 1 — Reset & Setup
    print("\n[Step 1/5] Setting up database...")
    if os.path.exists("grades.db"):
        os.remove("grades.db")
    create_tables()

    # Step 2 — Seed data
    print("\n[Step 2/5] Inserting sample data...")
    seed()

    # Step 3 — Validate
    print("\n[Step 3/5] Running data quality checks...")
    run_all_checks()

    # Step 4 — Analyse
    print("\n[Step 4/5] Running analytics...")
    print_all_analytics()

    # Step 5 — Export
    print("\n[Step 5/5] Exporting CSV reports...")
    export_all()

    print("\n✅ Pipeline complete! Check the /reports folder for your CSV files.\n")


if __name__ == "__main__":
    main()
