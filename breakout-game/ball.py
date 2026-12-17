import random
from turtle import Turtle

import settings


class Ball(Turtle):
    """The ball. dx and dy are the pixels it moves in one frame."""

    def __init__(self):
        super().__init__(shape="circle")
        self.penup()
        self.color(settings.BALL_COLOR)
        self.shapesize(settings.BALL_SIZE / 20)
        self.radius = settings.BALL_SIZE / 2
        self.dx = 0
        self.dy = 0
        self.reset_position()

    def move(self):
        self.goto(self.xcor() + self.dx, self.ycor() + self.dy)

    def bounce_x(self):
        self.dx = -self.dx

    def bounce_y(self):
        self.dy = -self.dy

    def reset_position(self):
        """Return to the start and launch upward, left or right at random."""
        self.goto(0, settings.BALL_START_Y)
        self.dx = random.choice([-1, 1]) * settings.BALL_SPEED
        self.dy = settings.BALL_SPEED
