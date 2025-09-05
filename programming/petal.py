#!/usr/bin/env python3
import turtle
from turtle import *

hideturtle()
color('black', 'magenta')

start = turtle.pos()


# This is the definition of left_turn, as before.
def left_turn():
    for i in range(10):
        forward(15)
        left(9)


# This is definition of petal
def petal():
    begin_fill()
    left_turn()  # Calls the left_turn function
    left(90)
    left_turn()  # Calls left_turn again
    left(90)
    end_fill()


def flower():
    for i in range(5):
        petal()
        right(360 / 5)


def move(offset):
    turtle.setx(start[0] + offset)


for i in range(5):
    flower()
    penup()
    move((i + 1) * 55)
    pendown()

bye()
