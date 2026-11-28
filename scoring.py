"""Rules for calculating the score and grade."""

CORRECT_MARKS = 4
WRONG_PENALTY = 1


def get_grade(percentage):
    if percentage >= 80:
        return "A"
    if percentage >= 60:
        return "B"
    if percentage >= 40:
        return "C"
    return "Fail"


def get_total_marks(quiz):
    return len(quiz["questions"]) * CORRECT_MARKS


def calculate_result(quiz, answers):
    
    correct = wrong = unanswered = 0

    for question, chosen in zip(quiz["questions"], answers):
        if chosen is None:
            unanswered += 1
        elif chosen == question["answer"]:
            correct += 1
        else:
            wrong += 1

    score = correct * CORRECT_MARKS - wrong * WRONG_PENALTY
    score = max(score, 0)  # the score is never below 0
    total = get_total_marks(quiz)
    percentage = round(score / total * 100, 2)

    return {
        "correct": correct,
        "wrong": wrong,
        "unanswered": unanswered,
        "score": score,
        "total": total,
        "percentage": percentage,
        "grade": get_grade(percentage),
    }
