
# Quiz Leaderboard

A Python-based quiz leaderboard that calculates student performance from CSV quiz results.

## Features
- Selects the best attempt for each student in each quiz.
- Handles student names with different capitalization or extra spaces.
- Calculates the average percentage across valid quizzes.
- Sorts students by score, with alphabetical tie-breaking.
- Skips invalid records and reports their row numbers and reasons.
- Provides a responsive web interface using Flask.

## Requirements
- Python 3
- Flask

## Setup

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the command-line version

```bash
python main.py
```

## Run the web application

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser.

IN ORDER TO CHECK WHETHER MOBILE VIEW WORKS YOU CAN USE CTRL+SHIFT+I AND SELECT THE VIEW YOU WANT TO EXPEREINCE

## Run tests

```bash
python -m unittest discover -s . -p "test_leaderboard.py" -v
```

## CSV Format

The input file is `results.csv`.

Required columns:

`name, quiz, score, total, date`

## Project Structure

- `leaderboard.py` – leaderboard calculation logic
- `main.py` – command-line interface
- `app.py` – Flask application
- `templates/` – HTML page
- `static/` – CSS styling
- `test_leaderboard.py` – automated tests
- `results.csv` – sample quiz data
