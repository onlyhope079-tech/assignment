# Q16: Write a function to find the greatest among three numbers.
# Assignment 4 - Q16: Find the greatest of three numbers using a function

def greatest(a, b, c):
    return max(a, b, c)

first = float(input("Enter first number: "))
second = float(input("Enter second number: "))
third = float(input("Enter third number: "))

print("Greatest number:", greatest(first, second, third))
