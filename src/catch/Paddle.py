# Paddle class

from pyray import *

from .Collision import CollisionWalls

class Paddle:
    # Init
    def __init__(self, window_size: Vector2, paddle_size: Vector2, speed: float, paddle_color: Color) -> None:
        self.Position = Vector2(window_size.x / 2 - paddle_size.x / 2, window_size.y/1.25)
        self.WindowSize = window_size
        self.Size = paddle_size
        self.Speed = speed
        self.Color = paddle_color
        self.Collision = CollisionWalls(window_size, self)
        # DirectionLock is to lock some x directions and not go there
        self.DirectionLock = 0
    # Reset at the start of each game
    def Reset(self):
        self.Position = Vector2(self.WindowSize.x / 2 - self.Size.x / 2, self.WindowSize.y / 1.25)
        self.DirectionLock = 0
    # Get collisions and look
    def GetRect(self):
        return Rectangle(int(self.Position.x), int(self.Position.y), int(self.Size.x), int(self.Size.y))
    # Draw
    def Draw(self):
        draw_rectangle_rec(self.GetRect(), self.Color)
    # Move each fram. Consider locked directions
    def Move(self, direction: int):
        if self.DirectionLock == -1 and direction == -1:
            direction = 0
            self.DirectionLock = 0
        if self.DirectionLock == 1 and direction== 1:
            direction = 0
            self.DirectionLock = 0

        self.Position.x += self.Speed * direction
    # Colided function - like in ball
    def Collided(self, collided_with):
        if collided_with == 0:
            self.Position.x += self.Speed
            self.DirectionLock = -1
        elif collided_with == 2:
            self.Position.x -= self.Speed
            self.DirectionLock = 1
