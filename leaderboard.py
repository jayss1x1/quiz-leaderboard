import csv


def generate_leaderboard(file_path):
    students = {}
    invalid_records = []

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row_number, row in enumerate(reader, start=2):
            try:
                name = row["name"].strip()
                quiz = row["quiz"].strip()
                score = float(row["score"])
                total = float(row["total"])

                if not name or not quiz:
                    raise ValueError("Missing name or quiz")

                if total <= 0:
                    raise ValueError("Invalid total")

                if score < 0 or score > total:
                    raise ValueError("Invalid score")

                percentage = (score / total) * 100

                student_key = name.casefold()
                quiz_key = quiz.casefold()

                if student_key not in students:
                    students[student_key] = {
                        "name": name,
                        "quizzes": {}
                    }

                previous_score = students[student_key]["quizzes"].get(quiz_key)

                if previous_score is None or percentage > previous_score:
                    students[student_key]["quizzes"][quiz_key] = percentage

            except (ValueError, KeyError, TypeError) as error:
                invalid_records.append({
                    "row": row_number,
                    "reason": str(error)
                })

    leaderboard = []

    for student in students.values():
        scores = list(student["quizzes"].values())

        if scores:
            average = sum(scores) / len(scores)

            leaderboard.append({
                "name": student["name"],
                "average": round(average, 2),
                "quiz_count": len(scores)
            })

    leaderboard.sort(key=lambda student: (
        -student["average"],
        student["name"].casefold()
    ))

    for rank, student in enumerate(leaderboard, start=1):
        student["rank"] = rank

    return leaderboard, invalid_records