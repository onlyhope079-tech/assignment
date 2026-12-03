# Q17: Write a program to check whether a number is even or odd using a bitwise operator.
number = int(input("Enter an integer: "))

if number & 1:
    print("Odd number")
else:
    print("Even number")
