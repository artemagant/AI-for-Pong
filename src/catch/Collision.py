# Every collision type
from pyray import *

# Check for collision between paddle and ball
class CollisionPlay:
    def __init__(self, paddle, ball) -> None:
        self.Paddle = paddle
        self.Ball = ball

    def Check(self):
        if check_collision_recs(self.Paddle.GetRect(), self.Ball.GetRect()):
            self.Ball.Collided()
            return True

# Check for collision between object and wall
class CollisionWalls:
    def __init__(self, window_size, obj) -> None:
        self.WindowSize = window_size
        self.Object = obj
        self.Walls = None

    def GetWalls(self):
        walls = []
        walls.append(Rectangle(-9, 0, 10, self.WindowSize.y))
        walls.append(Rectangle(0, -9, self.WindowSize.x, 10))
        walls.append(Rectangle(self.WindowSize.x, 0, 10, self.WindowSize.y))
        walls.append(Rectangle(0, self.WindowSize.y, self.WindowSize.x, 10))


        return walls

    def Check(self):
        if not self.Walls:
            self.Walls = self.GetWalls()
        for i in range(len(self.Walls)):
            if check_collision_recs(self.Object.GetRect(), self.Walls[i]):
                self.Object.Collided(i)
