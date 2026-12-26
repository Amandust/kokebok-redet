# Kokeboka

A shared digital cookbook built with Flask and SQLite.
Student-defined project for PRO1002 Backend Essentials.

## Run the project

You need Python 3 installed.

```
pip install flask
python seed.py
python app.py
```

Open http://127.0.0.1:5001 in your browser.

`seed.py` creates the database and adds example recipes.
Running it again resets the database and deletes any recipes you have added.

## Features

- See all recipes, newest first
- Open a recipe to see ingredients and instructions

## Files

- `app.py`: the routes (pages)
- `db.py`: opens the database
- `schema.sql`: describes the tables
- `seed.py`: adds example data
- `templates/`: the HTML pages

Names in the code are in Norwegian, for example `oppskrifter` (recipes).