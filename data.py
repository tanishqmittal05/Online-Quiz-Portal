
from werkzeug.security import generate_password_hash

USERS = {
    "teacher": {"name": "Teacher", "role": "teacher",
                "password": generate_password_hash("teacher123")},
    "tanishq": {"name": "tanishq", "role": "student",
              "password": generate_password_hash("tani123")},
    "priya": {"name": "Priya", "role": "student",
              "password": generate_password_hash("priya123")},
    "amit": {"name": "Amit", "role": "student",
             "password": generate_password_hash("amit123")},
}

QUIZZES = {
    "python": {
        "title": "Python Basics",
        "questions": [
            {"text": "Which keyword is used to define a function?",
             "options": ["func", "def", "function", "define"], "answer": "def"},
            {"text": "Which data type is immutable?",
             "options": ["list", "dictionary", "set", "tuple"], "answer": "tuple"},
            {"text": "What is the output of 7 // 2?",
             "options": ["3.5", "3", "4", "1"], "answer": "3"},
            {"text": "Which symbol starts a comment?",
             "options": ["//", "#", "/*", "--"], "answer": "#"},
            {"text": "What does len([1, 2, 3]) return?",
             "options": ["2", "3", "4", "6"], "answer": "3"},
        ],
    },
    "web": {
        "title": "Web Basics",
        "questions": [
            {"text": "What does HTML stand for?",
             "options": ["HyperText Markup Language", "HighText Machine Language",
                         "Hyper Tool Multi Language", "Home Text Markup Language"],
             "answer": "HyperText Markup Language"},
            {"text": "Which language is used to style web pages?",
             "options": ["HTML", "Python", "CSS", "SQL"], "answer": "CSS"},
            {"text": "Which HTTP method is usually used to submit a form with a password?",
             "options": ["GET", "POST", "DELETE", "HEAD"], "answer": "POST"},
            {"text": "Flask is a ____.",
             "options": ["Database", "Web framework", "Browser", "Operating system"],
             "answer": "Web framework"},
        ],
    },
}
