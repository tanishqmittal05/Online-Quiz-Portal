"""Online Quiz Portal - main Flask application (routes only)."""

import secrets
from functools import wraps

from flask import Flask, abort, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash

import storage
from data import QUIZZES, USERS
from scoring import calculate_result, get_total_marks

MAX_LOGIN_ATTEMPTS = 3

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)  


def login_required(role=None):
    def decorator(view):
        @wraps(view)
        def wrapper(*args, **kwargs):
            if session.get("username") not in USERS:
                flash("Please log in first.")
                return redirect(url_for("login"))
            if role and USERS[session["username"]]["role"] != role:
                abort(403)  
            return view(*args, **kwargs)
        return wrapper
    return decorator


@app.after_request
def disable_cache(response):
    response.headers["Cache-Control"] = "no-store"
    return response


def home_page_for(username):
    if USERS[username]["role"] == "teacher":
        return url_for("teacher_dashboard")
    return url_for("quiz_list")


@app.route("/", methods=["GET", "POST"])
def login():
    if session.get("username") in USERS:
        return redirect(home_page_for(session["username"]))

    error = None
    if request.method == "POST":
        username = request.form.get("username", "").strip().lower()
        password = request.form.get("password", "")
        user = USERS.get(username)

        if user is None:
            error = "Invalid username or password."
        elif storage.get_failed_logins(username) >= MAX_LOGIN_ATTEMPTS:
            error = "Account blocked after 3 failed attempts."
        elif check_password_hash(user["password"], password):
            storage.set_failed_logins(username, 0)
            session.clear()
            session["username"] = username
            session["name"] = user["name"]
            session["role"] = user["role"]
            return redirect(home_page_for(username))
        else:
            failed = storage.get_failed_logins(username) + 1
            storage.set_failed_logins(username, failed)
            left = MAX_LOGIN_ATTEMPTS - failed
            if left > 0:
                error = f"Invalid username or password. Attempts left: {left}"
            else:
                error = "Account blocked after 3 failed attempts."

    return render_template("login.html", error=error)


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.")
    return redirect(url_for("login"))


@app.route("/quizzes")
@login_required()
def quiz_list():
    attempts = storage.get_attempts(session["username"])
    rows = []
    for quiz_id, quiz in QUIZZES.items():
        rows.append({
            "id": quiz_id,
            "title": quiz["title"],
            "count": len(quiz["questions"]),
            "total": get_total_marks(quiz),
            "attempted": quiz_id in attempts,
        })
    return render_template("quizzes.html", quizzes=rows)


@app.route("/quiz/<quiz_id>", methods=["GET", "POST"])
@login_required(role="student")
def attempt_quiz(quiz_id):
    quiz = QUIZZES.get(quiz_id)
    if quiz is None:
        abort(404)

    username = session["username"]
    if quiz_id in storage.get_attempts(username):
        flash("You have already attempted this quiz.")
        return redirect(url_for("student_dashboard"))

    error = None
    if request.method == "POST":
        answers = [request.form.get(f"q{i}") for i in range(len(quiz["questions"]))]

        if all(answer is None for answer in answers):
            error = "Please answer at least one question before submitting."
        else:
            result = calculate_result(quiz, answers)
            storage.save_attempt(username, quiz_id, result)
            return redirect(url_for("show_result", quiz_id=quiz_id))

    return render_template("attempt.html", quiz=quiz, error=error)


@app.route("/result/<quiz_id>")
@login_required(role="student")
def show_result(quiz_id):
    result = storage.get_attempts(session["username"]).get(quiz_id)
    if result is None or quiz_id not in QUIZZES:
        abort(404)
    return render_template("result.html", title=QUIZZES[quiz_id]["title"], result=result)


@app.route("/dashboard")
@login_required(role="student")
def student_dashboard():
    attempts = storage.get_attempts(session["username"])
    rows = [{"title": QUIZZES[quiz_id]["title"], **result}
            for quiz_id, result in attempts.items() if quiz_id in QUIZZES]
    return render_template("student_dashboard.html", attempts=rows)


@app.route("/teacher")
@login_required(role="teacher")
def teacher_dashboard():
    rows = []
    for username, user in USERS.items():
        if user["role"] != "student":
            continue
        attempts = storage.get_attempts(username)
        for quiz_id, quiz in QUIZZES.items():
            rows.append({
                "student": user["name"],
                "quiz": quiz["title"],
                "result": attempts.get(quiz_id),  # None = not attempted
            })
    return render_template("teacher_dashboard.html", rows=rows)


@app.errorhandler(403)
def forbidden(error):
    return render_template("error.html", message="You are not allowed to open this page."), 403


@app.errorhandler(404)
def not_found(error):
    return render_template("error.html", message="Page not found."), 404


if __name__ == "__main__":
    app.run(debug=True)
