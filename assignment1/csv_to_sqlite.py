"""Task 3: read users from a CSV file and save them in SQLite."""

import csv
import sqlite3
from pathlib import Path

CSV_FILE = Path(__file__).parent / "data" / "users.csv"
DB_FILE = "users.db"


def import_users(db, csv_file):
    """Step 1: save every valid row, and print a message for each row that is skipped."""
    db.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id    INTEGER PRIMARY KEY,
            name  TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)
    # utf-8-sig also reads CSV files saved by Excel.
    with open(csv_file, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file, restval="")  # restval fills in missing values with ""
        for row in reader:
            name = row["name"].strip()
            email = row["email"].strip().lower()

            if not name or "@" not in email:
                print(f"Skipped line {reader.line_num}: missing name or invalid email")
                continue
            try:
                # The ? marks keep the values separate from the SQL, which prevents SQL injection.
                db.execute("INSERT INTO users (name, email) VALUES (?, ?)", (name, email))
            except sqlite3.IntegrityError:  # the UNIQUE rule refused a repeated email
                print(f"Skipped line {reader.line_num}: {email} is already saved")
    db.commit()


def show_users(db):
    """Step 2: read the users back from the database and print them."""
    for user_id, name, email in db.execute("SELECT id, name, email FROM users"):
        print(f"{user_id} | {name} | {email}")


def main():
    db = sqlite3.connect(DB_FILE)
    import_users(db, CSV_FILE)
    show_users(db)
    db.close()


if __name__ == "__main__":
    main()
