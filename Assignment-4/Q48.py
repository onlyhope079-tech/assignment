# Assignment 4 - Q48: Evaluate a mathematical expression using math module

import math

x = float(input("Enter a value for x: "))

# Expression: sqrt(x^2 + 4)
if x * x + 4 >= 0:
    result = math.sqrt(x ** 2 + 4)
    print("Result:", result)
