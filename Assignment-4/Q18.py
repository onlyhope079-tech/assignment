# Q18: Write a function to check whether a number is prime.
# Assignment 4 - Q18: Check whether a number is prime using a function

def is_prime(number):
    if number < 2:
        return False

    for value in range(2, int(number ** 0.5) + 1):
        if number % value == 0:
            return False
    return True

number = int(input("Enter an integer: "))

if is_prime(number):
    print(number, "is a prime number.")
else:
    print(number, "is not a prime number.")
