"""Shared configuration values for the Breakout game."""

# Screen
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
BACKGROUND_COLOR = "black"
TEXT_COLOR = "white"
FRAME_DELAY_MS = 16          # about 60 frames per second
SERVE_DELAY_FRAMES = 60      # short pause before the ball starts moving

# Paddle
PADDLE_WIDTH = 120
PADDLE_HEIGHT = 20
PADDLE_Y = -250
PADDLE_STEP = 8              # pixels per frame while an arrow key is held
PADDLE_COLOR = "white"

# Ball
BALL_SIZE = 20               # diameter
BALL_SPEED = 5               # pixels per frame
BALL_MIN_X_SPEED = 2         # stops the ball from going almost straight up
BALL_START_Y = -100
BALL_COLOR = "white"

# Bricks
BRICK_ROWS = 5
BRICK_COLUMNS = 10
BRICK_WIDTH = 70
BRICK_HEIGHT = 22
BRICK_GAP = 6
BRICK_TOP_Y = 220
BRICK_COLORS = ["red", "orange", "yellow", "green", "blue"]

# Rules
STARTING_LIVES = 3
POINTS_PER_BRICK = 10
