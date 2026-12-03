# Q41: Write a Python program to create a user-defined module containing a function to calculate the square of a number and import it into another program.
# Assignment 4 - Q41: Import and use a user-defined square module

import square_module

number = float(input("Enter a number: "))
print("Square:", square_module.square(number))
