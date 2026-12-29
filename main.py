from leaderboard import generate_leaderboard

leaderboard, invalid_records = generate_leaderboard("results.csv")

print("\nQUIZ LEADERBOARD")
print("-" * 40)

for student in leaderboard:
    print(
        student["rank"],
        student["name"],
        str(student["average"]) + "%",
        "| Quizzes:", student["quiz_count"]
    )

print("\nInvalid records:", len(invalid_records))

for record in invalid_records:
    print(record)