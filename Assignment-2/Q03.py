# Name: U K Prajapati
# Assignment 2 - Q3: Remainder without modulus operator

dividend = int(input("Enter dividend: "))
divisor = int(input("Enter divisor: "))

if divisor != 0:
    remainder = dividend - (dividend // divisor) * divisor
    print("Remainder:", remainder)
else:
    print("Division by zero is not allowed.")
