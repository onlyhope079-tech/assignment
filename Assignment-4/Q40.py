# Q40: Write a program to demonstrate how local variables behave when two different functions use variables with the same name.
# Assignment 4 - Q40: Demonstrate local variables with the same name in different functions

def first_function():
    value = 100
    print("Value in first function:", value)

def second_function():
    value = 200
    print("Value in second function:", value)

first_function()
second_function()
