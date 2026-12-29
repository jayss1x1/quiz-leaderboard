
import csv
import os
import tempfile
import unittest

from leaderboard import generate_leaderboard


class TestLeaderboard(unittest.TestCase):

    def run_with_csv(self, rows):
        temp = tempfile.NamedTemporaryFile(
            mode="w", newline="", encoding="utf-8",
            suffix=".csv", delete=False
        )

        try:
            writer = csv.writer(temp)
            writer.writerow(["name", "quiz", "score", "total", "date"])
            writer.writerows(rows)
            temp.close()

            return generate_leaderboard(temp.name)
        finally:
            os.unlink(temp.name)

    def test_best_attempt_and_name_normalization(self):
        board, _ = self.run_with_csv([
            [" Meena ", "Math", 7, 10, "2026-12-01"],
            ["meena", "Math", 9, 10, "2026-12-02"],
        ])

        self.assertEqual(len(board), 1)
        self.assertEqual(board[0]["average"], 90.0)

    def test_average_across_quizzes(self):
        board, _ = self.run_with_csv([
            ["Asha", "Math", 8, 10, "2026-12-01"],
            ["Asha", "Science", 6, 10, "2026-12-02"],
        ])

        self.assertEqual(board[0]["average"], 70.0)
        self.assertEqual(board[0]["quiz_count"], 2)

    def test_invalid_records_are_skipped(self):
        board, invalid = self.run_with_csv([
            ["Ravi", "Math", "", 10, "2026-12-01"],
            ["Meena", "Science", 12, 10, "2026-12-02"],
        ])

        self.assertEqual(len(board), 0)
        self.assertEqual(len(invalid), 2)

    def test_ties_are_sorted_alphabetically(self):
        board, _ = self.run_with_csv([
            ["Ravi", "Math", 8, 10, "2026-12-01"],
            ["Asha", "Math", 8, 10, "2026-12-01"],
        ])

        self.assertEqual(board[0]["name"], "Asha")
        self.assertEqual(board[1]["name"], "Ravi")


if __name__ == "__main__":
    unittest.main()
