# Ball class

import random

from pyray import *

from .Collision import CollisionWalls

class Ball:
    # Inition
    def __init__(self, window_size: Vector2, ball_radius: float, speed, color) -> None:
        self.Position = Vector2(window_size.x / 2 - ball_radius / 2, window_size.y / 5)
        self.WindowSize = window_size
        self.Radius = ball_radius
        self.Speed = speed
        self.Color = color
        self.Direction = Vector2(0, 1)
        self.Lost = False
        self.Collision = CollisionWalls(window_size, self)
    # Reset the ball at the start of each new game - it is random every time
    def Reset(self):
        x = random.uniform(self.Radius * 2, self.WindowSize.x - self.Radius * 2)
        self.Position = Vector2(x, self.WindowSize.y / 5)
        self.Direction = vector2_normalize(Vector2(random.uniform(-0.7, 0.7), 1))
        self.Lost = False


    # Get rectangle for collisions
    def GetRect(self):
        return Rectangle(self.Position.x - self.Radius * 1.25, self.Position.y - self.Radius * 1.25, self.Radius * 1.5, self.Radius * 1.5)
    # Draw ball
    def Draw(self):
        draw_circle(int(self.Position.x - self.Radius / 2), int(self.Position.y - self.Radius / 2), self.Radius, self.Color)
        # This is to draw collisions - debug
        #draw_rectangle_rec(self.GetRect(), RED)
    # Move ball every frame
    def Move(self):
        self.Position.x += self.Speed * self.Direction.x
        self.Position.y += self.Speed * self.Direction.y
    # This function is called, if ball have collided with anything
    def Collided(self, direction_from = 5):
        # Chech that is colleded object and deside that to do
        if direction_from == 5:
            self.Position.y -= 2
            self.Direction.y *= -1
            self.Direction.x = random.randint(-1, 1)
            self.Direction = vector2_normalize(self.Direction)
        elif direction_from == 0:
            self.Position.x += 2
            self.Direction.x *= -1
        elif direction_from == 1:
            self.Position.y += 2
            self.Direction.y *= -1
        elif direction_from == 2:
            self.Position.x -= 2
            self.Direction.x *= -1
        elif direction_from == 3:
            self.Lost = True
