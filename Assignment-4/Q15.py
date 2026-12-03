# Q15: Write a function to check whether a number is even or odd.
# Assignment 4 - Q15: Check whether a number is even or odd using a function

def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    return "Odd"

number = int(input("Enter an integer: "))
print("The number is", check_even_odd(number))
