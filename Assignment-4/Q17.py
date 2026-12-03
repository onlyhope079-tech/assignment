# Q17: Write a function to calculate the factorial of a number.
# Assignment 4 - Q17: Find factorial using a user-defined function

def factorial(number):
    result = 1
    for value in range(1, number + 1):
        result *= value
    return result

number = int(input("Enter a non-negative integer: "))

if number >= 0:
    print("Factorial:", factorial(number))
else:
    print("Factorial is not defined for negative integers.")
