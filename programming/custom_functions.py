#!/usr/bin/env python3

from turtle import *


# This is the function definition
def left_turn():
    # Start of left_turn's definition 
    for i in range(10):
        forward(15)
        left(9)
        # End of the for loop 
    # End of left_turn's definition


# This is the function call.
for i in range(4):
    left_turn()

bye()