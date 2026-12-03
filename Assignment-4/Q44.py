# Q44: Write a program to demonstrate importing a specific function from a module.
# Assignment 4 - Q44: Import a specific function from a module

from arithmetic_module import add

first = float(input("Enter first number: "))
second = float(input("Enter second number: "))

print("Sum:", add(first, second))
