# Game itself

import numpy as np

class GameEnv:
    # Init
    def __init__(self, ball, paddle, collision) -> None:
        self.Ball = ball
        self.Paddle = paddle
        self.CollisionPlay = collision
    # Reset each new game
    def Reset(self):
        self.Ball.Reset()
        self.Paddle.Reset()
        return self.State()
    # Get state of the game - possitions and directions
    def State(self):
        return np.array([
            self.Ball.Position.x, self.Ball.Position.y,
            self.Ball.Direction.x, self.Ball.Direction.y,
            self.Paddle.Position.x
        ], dtype=np.float32)
    # Make one frame of game
    def Frame(self, action): # action - 0 is Left; 1 is Still; 2 is Right
        reward = 0.0
        # If paddle hitted ball - good
        if self.CollisionPlay.Check():
            reward = 1.0
        self.Paddle.Collision.Check()
        self.Ball.Collision.Check()
        self.Paddle.Move(action - 1)
        self.Ball.Move()
        # If lost - bad
        if self.Ball.Lost:
            reward = -1.0

        return reward, self.Ball.Lost, self.State()
    # Draw game
    def Draw(self):
        self.Ball.Draw()
        self.Paddle.Draw()
