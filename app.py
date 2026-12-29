from flask import Flask, render_template
from leaderboard import generate_leaderboard

app = Flask(__name__)


@app.route("/")
def home():
    leaderboard, invalid_records = generate_leaderboard("results.csv")

    return render_template(
        "index.html",
        leaderboard=leaderboard,
        invalid_records=invalid_records
    )


if __name__ == "__main__":
    app.run(debug=True)