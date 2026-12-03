# Assignment 4 - Q14: Find square and cube using functions

def square(number):
    return number ** 2

def cube(number):
    return number ** 3

value = float(input("Enter a number: "))
print("Square:", square(value))
print("Cube:", cube(value))
