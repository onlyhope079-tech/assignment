# Q1: Write a program to perform addition, subtraction, multiplication and division on two numbers.
def calculate(first, second):
    print("Addition:", first + second)
    print("Subtraction:", first - second)
    print("Multiplication:", first * second)

    if second == 0:
        print("Division is not possible because the second number is zero.")
    else:
        print("Division:", round(first / second, 2))


try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    calculate(a, b)
except ValueError:
    print("Please enter valid numbers.")
