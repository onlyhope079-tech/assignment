a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))

if b != 0:
    print("Floor division:", a // b)
    print("Modulus:", a % b)
else:
    print("Division by zero is not allowed.")
