from turtle import Turtle

import settings


class Paddle(Turtle):
    """The player's paddle."""

    def __init__(self):
        super().__init__(shape="square")
        self.penup()
        self.color(settings.PADDLE_COLOR)
        # A turtle square is 20 x 20 pixels, so divide to get stretch factors.
        self.shapesize(stretch_wid=settings.PADDLE_HEIGHT / 20,
                       stretch_len=settings.PADDLE_WIDTH / 20)
        self.goto(0, settings.PADDLE_Y)

    def move_left(self):
        limit = -(settings.SCREEN_WIDTH - settings.PADDLE_WIDTH) / 2
        self.setx(max(self.xcor() - settings.PADDLE_STEP, limit))

    def move_right(self):
        limit = (settings.SCREEN_WIDTH - settings.PADDLE_WIDTH) / 2
        self.setx(min(self.xcor() + settings.PADDLE_STEP, limit))
