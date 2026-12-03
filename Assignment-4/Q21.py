# Q21: Write a function to calculate the sum of digits of a number.
# Assignment 4 - Q21: Find the sum of digits using a function

def sum_of_digits(number):
    number = abs(number)
    total = 0

    while number > 0:
        total += number % 10
        number //= 10

    return total

number = int(input("Enter an integer: "))
print("Sum of digits:", sum_of_digits(number))
