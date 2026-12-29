import csv

students = {}

with open("results.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        name = row["name"].strip()
        quiz = row["quiz"]
        score = row["score"]
        total = row["total"]

        if score == "" or total == "":
            continue

        score = float(score)
        total = float(total)

        if total <= 0 or score > total or score < 0:
            continue

        percentage = (score / total) * 100

        print(name, quiz, percentage)