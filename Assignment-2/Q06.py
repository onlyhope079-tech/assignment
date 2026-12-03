# Q6: Write a program to demonstrate the difference between / and // operators.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if b != 0:
    print("Normal division (/):", a / b)
    print("Floor division (//):", a // b)
else:
    print("Division by zero is not allowed.")
