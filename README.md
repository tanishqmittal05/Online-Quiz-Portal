# Online Quiz Portal (Python + Flask)

Students log in and attempt multiple-choice quizzes. The score and grade are calculated automatically.

## How to run
    pip install -r requirements.txt
    python app.py
Open http://127.0.0.1:5000

## Demo accounts
| Username | Password   | Role    |
|----------|------------|---------|
| teacher  | teacher123 | Teacher |
| tanishq  | tanishq123 | Student |
| priya    | priya123   | Student |
| amit     | amit123    | Student |

## Files
- `app.py` - routes, login and session
- `data.py` - users and questions
- `scoring.py` - score and grade rules
- `storage.py` - saving to `records.json`
- `templates/` - HTML pages
- `static/` - CSS

## Reset (unblock users and clear attempts)
Delete `records.json`.
