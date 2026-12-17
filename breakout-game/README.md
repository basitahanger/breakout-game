# Breakout Game

A beginner-friendly clone of the 1980s arcade game Breakout. Move the paddle, keep the ball in play and destroy every brick.

## Features
- 5 rows of 10 colored bricks
- Smooth paddle movement and wall, paddle and brick bouncing
- Aiming: where the ball hits the paddle changes its angle
- Score, 3 lives, win and game over messages
- Short pause before each serve

## Technologies
Python 3, the built-in `turtle` module, object-oriented programming.

## Folder structure
    breakout_game/
    ├── main.py        # game loop, controls, collisions
    ├── paddle.py      # Paddle class
    ├── ball.py        # Ball class
    ├── brick.py       # Brick class
    ├── scoreboard.py  # score, lives, messages
    ├── settings.py    # configuration values
    └── README.md

## Installation
1. Install Python 3 from https://www.python.org/downloads/
2. Extract `breakout_game.zip`.

Turtle is included in standard Python installations, so there is nothing to `pip install`. On some Linux systems you may need Tk: `sudo apt install python3-tk`.

## How to run
    cd breakout_game
    python main.py

Use `python3 main.py` on macOS or Linux. Close the window to quit.

## Controls
- Left arrow: move left
- Right arrow: move right

## Rules
- Each brick is worth 10 points.
- You start with 3 lives and lose one when the ball falls below the paddle.
- Destroy all bricks to win. Lose all lives and the game is over.
