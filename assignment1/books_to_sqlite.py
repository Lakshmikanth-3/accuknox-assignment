"""Task 1: get books from an API, save them in SQLite, then show them."""

import sqlite3

import requests

API_URL = "https://openlibrary.org/search.json"
SEARCH = "network security"
DB_FILE = "books.db"


def fetch_books():
    """Step 1: ask the API for ten books."""
    params = {"q": SEARCH, "limit": 10, "fields": "key,title,author_name,first_publish_year"}
    response = requests.get(API_URL, params=params, timeout=20)
    response.raise_for_status()  # raises an error if the API did not answer "OK"
    return response.json()["docs"]


def save_books(db, books):
    """Step 2: save each book in the database."""
    db.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id     TEXT PRIMARY KEY,
            title  TEXT,
            author TEXT,
            year   INTEGER
        )
    """)
    for book in books:
        book_id = book["key"]
        title = book["title"]
        year = book.get("first_publish_year")  # empty if the API does not know the year

        # The API sometimes repeats an author, so add each name only once.
        authors = []
        for name in book.get("author_name", ["Unknown"]):
            if name not in authors:
                authors.append(name)
        author = ", ".join(authors)

        # REPLACE means running the script twice does not save the same book twice.
        db.execute("INSERT OR REPLACE INTO books VALUES (?, ?, ?, ?)", (book_id, title, author, year))
    db.commit()


def show_books(db):
    """Step 3: read the books back from the database and print them."""
    for title, author, year in db.execute("SELECT title, author, year FROM books ORDER BY year"):
        print(f"{year or 'no year'} | {title} | {author}")


def main():
    try:
        books = fetch_books()
    except requests.RequestException as error:
        print("Could not get the books:", error)
        return

    db = sqlite3.connect(DB_FILE)
    save_books(db, books)
    show_books(db)
    db.close()


if __name__ == "__main__":
    main()
