import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
screen.bgcolor("black")

player = Player()
screen.listen()
screen.onkey(player.move_upwards, "Up")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    CarManager()
    CarManager().rand_position()
    CarManager().move()
