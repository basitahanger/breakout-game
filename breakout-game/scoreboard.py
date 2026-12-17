from turtle import Turtle

import settings


class Scoreboard(Turtle):
    """Keeps the score and lives, and writes all on-screen text."""

    def __init__(self):
        super().__init__(visible=False)
        self.penup()
        self.color(settings.TEXT_COLOR)
        self.score = 0
        self.lives = settings.STARTING_LIVES
        self.update_display()

    def update_display(self):
        self.clear()
        self.goto(0, settings.SCREEN_HEIGHT / 2 - 45)
        self.write(f"Score: {self.score}     Lives: {self.lives}",
                   align="center", font=("Courier", 18, "bold"))

    def increase_score(self):
        self.score += settings.POINTS_PER_BRICK
        self.update_display()

    def lose_life(self):
        self.lives -= 1
        self.update_display()

    def display_win_message(self):
        self._show_message("YOU WIN!")

    def display_game_over(self):
        self._show_message("GAME OVER")

    def _show_message(self, message):
        self.goto(0, -40)
        self.write(message, align="center", font=("Courier", 40, "bold"))
