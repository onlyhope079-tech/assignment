# Q43: Write a program to import the math module and calculate the square root and factorial of a number.
import math

try:
    number = int(input("Enter a non-negative integer: "))

    if number < 0:
        print("Please enter a non-negative integer.")
    else:
        print("Square root:", math.sqrt(number))
        print("Factorial:", math.factorial(number))
except ValueError:
    print("Please enter a valid whole number.")
