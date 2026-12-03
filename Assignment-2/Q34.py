# Q34: Write a program to calculate the factorial of a given number using a loop.
number = int(input("Enter a non-negative integer: "))

if number < 0:
    print("Factorial is not defined for negative numbers.")
else:
    factorial = 1
    for value in range(1, number + 1):
        factorial *= value
    print("Factorial:", factorial)
