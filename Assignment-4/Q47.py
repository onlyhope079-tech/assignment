# Q47: Write a program to use the random module to generate five random integers.
# Assignment 4 - Q47: Generate five random integers

import random

for i in range(5):
    print("Random number", i + 1, ":", random.randint(1, 100))
