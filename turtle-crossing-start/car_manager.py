COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10
from turtle import Turtle
import random

class CarManager(Turtle):
    def __init__(self):
        self.y_variable = 0
        super().__init__()
        self.penup()
        self.shape("square")
        self.color(random.choice(COLORS))
        self.goto(290, self.y_variable)

    def create_cars(self):
        


