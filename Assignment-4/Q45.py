# Q45: Write a program to demonstrate the use of the from module import * statement.
# Assignment 4 - Q45: Import all functions from a module

from arithmetic_module import *

first = float(input("Enter first number: "))
second = float(input("Enter second number: "))

print("Addition:", add(first, second))
print("Subtraction:", subtract(first, second))
print("Multiplication:", multiply(first, second))
print("Division:", divide(first, second))
