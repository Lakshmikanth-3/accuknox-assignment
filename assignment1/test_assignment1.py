"""Tests for the three scripts. No internet needed. Run: python -m pytest -q

":memory:" makes a temporary database that disappears after each test.
"""

import sqlite3

from books_to_sqlite import save_books
from csv_to_sqlite import CSV_FILE, import_users
from student_scores import calculate_average, draw_chart


# Task 1: books

def test_same_book_is_saved_only_once():
    db = sqlite3.connect(":memory:")
    save_books(db, [{"key": "1", "title": "Old title"}])
    save_books(db, [{"key": "1", "title": "New title"}])
    titles = db.execute("SELECT title FROM books").fetchall()
    db.close()
    assert titles == [("New title",)]


def test_repeated_and_missing_authors():
    db = sqlite3.connect(":memory:")
    save_books(db, [
        {"key": "1", "title": "Book A", "author_name": ["Asha", "Asha", "Ravi"]},
        {"key": "2", "title": "Book B"},
    ])
    authors = db.execute("SELECT author FROM books ORDER BY id").fetchall()
    db.close()
    assert authors == [("Asha, Ravi",), ("Unknown",)]


# Task 2: scores

def test_average():
    students = [{"name": "Asha", "score": 80}, {"name": "Ravi", "score": 90}]
    assert calculate_average(students) == 85


def test_chart_file_is_created(tmp_path):  # tmp_path is a temporary folder made by pytest
    chart = tmp_path / "chart.png"
    draw_chart([{"name": "Asha", "score": 80}], 80, chart)
    assert chart.exists()


# Task 3: users (data/users.csv has 4 good rows and 4 bad ones)

def test_only_good_rows_are_saved():
    db = sqlite3.connect(":memory:")
    import_users(db, CSV_FILE)
    names = db.execute("SELECT name FROM users ORDER BY id").fetchall()
    db.close()
    assert names == [("Asha Raman",), ("Vikram Iyer",), ("Fernandes, Maria",), ("Robert'); DROP TABLE users;--",)]


def test_importing_twice_adds_nobody_twice():
    db = sqlite3.connect(":memory:")
    import_users(db, CSV_FILE)
    import_users(db, CSV_FILE)
    count = db.execute("SELECT COUNT(*) FROM users").fetchone()
    db.close()
    assert count == (4,)
