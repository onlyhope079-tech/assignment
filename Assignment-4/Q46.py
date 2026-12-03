# Q46: Write a program to demonstrate importing a module using an alias.
# Assignment 4 - Q46: Import a module using an alias

import math as m

number = float(input("Enter a non-negative number: "))

if number >= 0:
    print("Square root:", m.sqrt(number))
else:
    print("Please enter a non-negative number.")
