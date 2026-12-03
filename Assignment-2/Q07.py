# Q7: Write a program to calculate the result of an arithmetic expression using multiple operators.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

result = a + b * c ** 2 - (a // 2)
print("Result of the expression:", result)
