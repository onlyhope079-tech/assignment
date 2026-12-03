# Q10: Write a program to demonstrate the use of ceil(), floor() and sqrt() functions.
# Assignment 4 - Q10: Demonstrate ceil(), floor() and sqrt()

import math

number = float(input("Enter a non-negative number: "))

if number >= 0:
    print("Ceiling:", math.ceil(number))
    print("Floor:", math.floor(number))
    print("Square root:", math.sqrt(number))
else:
    print("Square root is not defined for a negative number.")
