"""Breakout: run this file to play."""
import tkinter
import turtle

import settings
from ball import Ball
from brick import Brick
from paddle import Paddle
from scoreboard import Scoreboard


def create_screen():
    screen = turtle.Screen()
    # The small margin keeps the window border from hiding the play area.
    screen.setup(settings.SCREEN_WIDTH + 20, settings.SCREEN_HEIGHT + 20)
    screen.bgcolor(settings.BACKGROUND_COLOR)
    screen.title("Breakout")
    screen.tracer(0)  # we redraw manually with screen.update()
    return screen


def create_bricks():
    bricks = []
    step_x = settings.BRICK_WIDTH + settings.BRICK_GAP
    step_y = settings.BRICK_HEIGHT + settings.BRICK_GAP
    first_x = -step_x * (settings.BRICK_COLUMNS - 1) / 2
    for row in range(settings.BRICK_ROWS):
        color = settings.BRICK_COLORS[row % len(settings.BRICK_COLORS)]
        y = settings.BRICK_TOP_Y - row * step_y
        for column in range(settings.BRICK_COLUMNS):
            bricks.append(Brick(first_x + column * step_x, y, color))
    return bricks


class Game:
    """Connects the game objects and runs the game loop."""

    def __init__(self):
        self.screen = create_screen()
        self.paddle = Paddle()
        self.ball = Ball()
        self.bricks = create_bricks()
        self.scoreboard = Scoreboard()
        self.keys_held = set()
        self.wait_frames = settings.SERVE_DELAY_FRAMES
        self.is_running = True
        self.bind_keys()

    def bind_keys(self):
        # Remember which keys are held, so the paddle moves smoothly.
        self.screen.listen()
        for key in ("Left", "Right"):
            self.screen.onkeypress(lambda k=key: self.keys_held.add(k), key)
            self.screen.onkeyrelease(lambda k=key: self.keys_held.discard(k), key)

    def move_paddle(self):
        if "Left" in self.keys_held:
            self.paddle.move_left()
        if "Right" in self.keys_held:
            self.paddle.move_right()

    def check_walls(self):
        ball = self.ball
        side = settings.SCREEN_WIDTH / 2 - ball.radius
        top = settings.SCREEN_HEIGHT / 2 - ball.radius
        # Checking the direction too prevents a double bounce.
        if (ball.xcor() >= side and ball.dx > 0) or (ball.xcor() <= -side and ball.dx < 0):
            ball.bounce_x()
        if ball.ycor() >= top and ball.dy > 0:
            ball.bounce_y()

    def check_paddle(self):
        ball, paddle = self.ball, self.paddle
        if ball.dy >= 0:
            return
        half_width = settings.PADDLE_WIDTH / 2
        paddle_top = paddle.ycor() + settings.PADDLE_HEIGHT / 2
        offset = ball.xcor() - paddle.xcor()
        if (abs(offset) <= half_width + ball.radius
                and paddle.ycor() <= ball.ycor() <= paddle_top + ball.radius):
            ball.sety(paddle_top + ball.radius)
            ball.bounce_y()
            # Aim: hitting nearer an edge sends the ball out at a wider angle.
            ratio = max(-1, min(1, offset / half_width))
            speed = max(abs(ratio) * settings.BALL_SPEED * 1.2,
                        settings.BALL_MIN_X_SPEED)
            direction = 1 if offset > 0 else -1 if offset < 0 else (1 if ball.dx > 0 else -1)
            ball.dx = direction * speed

    def check_bricks(self):
        ball = self.ball
        half_width = settings.BRICK_WIDTH / 2
        half_height = settings.BRICK_HEIGHT / 2
        for brick in self.bricks:
            offset_x = ball.xcor() - brick.xcor()
            offset_y = ball.ycor() - brick.ycor()
            # Distance from the ball's center to the nearest point of the brick.
            gap_x = max(abs(offset_x) - half_width, 0)
            gap_y = max(abs(offset_y) - half_height, 0)
            if gap_x ** 2 + gap_y ** 2 > ball.radius ** 2:
                continue

            # The smaller overlap tells us which face of the brick was hit.
            overlap_x = half_width + ball.radius - abs(offset_x)
            overlap_y = half_height + ball.radius - abs(offset_y)
            toward_x = offset_x * ball.dx < 0
            toward_y = offset_y * ball.dy < 0
            if toward_x and (overlap_x < overlap_y or not toward_y):
                ball.bounce_x()
            elif toward_y:
                ball.bounce_y()

            brick.remove()
            self.bricks.remove(brick)
            self.scoreboard.increase_score()
            break  # one brick per frame; also makes removing inside the loop safe

    def check_missed_ball(self):
        if self.ball.ycor() >= -settings.SCREEN_HEIGHT / 2 - self.ball.radius:
            return
        self.scoreboard.lose_life()
        if self.scoreboard.lives <= 0:
            self.end_game()
            self.scoreboard.display_game_over()
        else:
            self.ball.reset_position()
            self.wait_frames = settings.SERVE_DELAY_FRAMES

    def end_game(self):
        self.is_running = False
        self.ball.hideturtle()

    def update(self):
        """Advance the game by one frame."""
        self.move_paddle()
        if self.wait_frames > 0:
            self.wait_frames -= 1
            return
        self.ball.move()
        self.check_walls()
        self.check_paddle()
        self.check_bricks()
        if not self.bricks:
            self.end_game()
            self.scoreboard.display_win_message()
            return
        self.check_missed_ball()

    def game_loop(self):
        try:
            self.update()
            self.screen.update()
            if self.is_running:
                self.screen.ontimer(self.game_loop, settings.FRAME_DELAY_MS)
        except (turtle.Terminator, tkinter.TclError):
            pass  # the window was closed


def main():
    game = Game()
    game.game_loop()
    game.screen.mainloop()


if __name__ == "__main__":
    main()
