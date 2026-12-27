# Assignment 1

Three small Python scripts. Tested on Python 3.14, Windows 11.

```
pip install -r requirements.txt

python books_to_sqlite.py       # Task 1: books from an API, saved in books.db

python scores_api.py            # Task 2: start the sample scores API and leave it running
python student_scores.py        #         in a second terminal: average score and scores.png

python csv_to_sqlite.py         # Task 3: data/users.csv, saved in users.db

python -m pytest -q             # tests, no internet needed
```

The student scores and users are made up. To change a search, address or file name, edit the values at the top of each script.
