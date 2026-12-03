# Assignment 4 - Q6: Find square root using math.sqrt()

import math

number = float(input("Enter a non-negative number: "))

if number >= 0:
    print("Square root:", math.sqrt(number))
else:
    print("Square root is not defined for a negative number.")
