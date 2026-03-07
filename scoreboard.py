from pathlib import Path
import json
from turtle import Turtle

DATA_FILE = Path("data.txt")


class Scoreboard(Turtle):

    def __init__(self, username):
        super().__init__()
        self.username = username.strip().lower()
        self.score = 0
        self.user_scores = self._load_user_scores()
        self.high_score = self.user_scores.get(self.username, 0)

        self.color("white")
        self.penup()
        self.goto(0, 270)
        self.hideturtle()
        self.update_scoreboard()

    def _load_user_scores(self):
        if not DATA_FILE.exists():
            return {}

        try:
            content = DATA_FILE.read_text(encoding="utf-8").strip()
            if not content:
                return {}

            # Support old file format where data.txt had only one integer.
            if content.isdigit():
                return {}

            data = json.loads(content)
            if isinstance(data, dict):
                cleaned_scores = {}
                for user, score in data.items():
                    try:
                        cleaned_scores[str(user).lower()] = int(score)
                    except (TypeError, ValueError):
                        continue
                return cleaned_scores
        except (OSError, json.JSONDecodeError):
            return {}

        return {}

    def _save_user_scores(self):
        DATA_FILE.write_text(
            json.dumps(self.user_scores, indent=2),
            encoding="utf-8",
        )

    def update_scoreboard(self):
        self.clear()
        self.write(
            f"Score: {self.score}  Your Best: {self.high_score}",
            align="center",
            font=("Arial", 24, "normal"),
        )

    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            self.user_scores[self.username] = self.high_score
            self._save_user_scores()

        self.score = 0
        self.update_scoreboard()

    def increase_score(self):
        self.score += 1
        self.update_scoreboard()
