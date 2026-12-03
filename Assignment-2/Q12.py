# Q12: Write a program to demonstrate AND, OR and NOT logical operators.
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Both numbers are positive (AND):", a > 0 and b > 0)
print("At least one number is positive (OR):", a > 0 or b > 0)
print("First number is not positive (NOT):", not (a > 0))
