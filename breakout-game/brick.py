from turtle import Turtle

import settings


class Brick(Turtle):
    """One destroyable brick."""

    def __init__(self, x, y, color):
        super().__init__(shape="square")
        self.penup()
        self.color(color)
        self.shapesize(stretch_wid=settings.BRICK_HEIGHT / 20,
                       stretch_len=settings.BRICK_WIDTH / 20)
        self.goto(x, y)

    def remove(self):
        self.hideturtle()
