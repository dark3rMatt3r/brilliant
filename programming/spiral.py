#!/usr/bin/env python3
from turtle import *

color('black', 'magenta')


def left_turn(length):
    for j in range(10):
        forward(length / 10)
        left(9)


def petal(size):
    begin_fill()
    left_turn(size)
    left(90)
    left_turn(size)
    left(90)
    end_fill()


# Loop through the "petal spiral"
# for i in range(0, 200, 10):
#     petal(i)  # Petal takes an input for size
#     right(360 / 10)

for i in range(200, 0, -10):
    petal(i)
    right(360 / 10)

bye()
