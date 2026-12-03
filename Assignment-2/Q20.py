# Q20: Write a program to evaluate expressions and demonstrate Python operator precedence.
a = int(input("Enter a: "))
b = int(input("Enter b: "))
c = int(input("Enter c: "))

print("a + b * c =", a + b * c)
print("(a + b) * c =", (a + b) * c)
print("a ** 2 + b ** 2 =", a ** 2 + b ** 2)
print("a + b / c =", a + b / c if c != 0 else "Cannot divide by zero")
