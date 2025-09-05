#!/usr/bin/env python3

from turtle import *

width(2)


def circle(size):
    penup()
    forward(size * 30 / 3.14)
    pendown()
    left(90)
    for i in range(60):
        forward(size)
        left(6)
    right(90)
    penup()
    back(size * 30 / 3.14)
    pendown()


# circle(1)
# circle(3)
# circle(9)
# circle(12)
# circle(15)
# circle(23)
# circle()

for i in range(27):
    circle(i * 5)

bye()
