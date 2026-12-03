# Q27: Write a function that accepts three numbers and returns the greatest number.
# Assignment 4 - Q27: Find the greatest of three numbers using a function

def greatest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

print("Greatest number:", greatest_of_three(a, b, c))
