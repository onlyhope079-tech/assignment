# Q42: Write a program to create a module containing functions for addition, subtraction, multiplication and division.
# Assignment 4 - Q42: Import and use arithmetic functions from a module

import arithmetic_module

first = float(input("Enter first number: "))
second = float(input("Enter second number: "))

print("Addition:", arithmetic_module.add(first, second))
print("Subtraction:", arithmetic_module.subtract(first, second))
print("Multiplication:", arithmetic_module.multiply(first, second))
print("Division:", arithmetic_module.divide(first, second))
