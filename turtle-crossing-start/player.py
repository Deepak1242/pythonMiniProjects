STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280
from turtle import Turtle


class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.goto(STARTING_POSITION)
        self.color("White")
        self.setheading(90)
        self.shape("turtle")

    def move_upwards(self):
        self.forward(MOVE_DISTANCE)