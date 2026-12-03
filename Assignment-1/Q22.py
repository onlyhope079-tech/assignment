# Q22: Write a program to display the data type of different variables using type().
# Assignment 1 - Q22: Demonstrate the type() function
items = [100, 10.5, "Python", [1, 2], (1, 2), {"a": 1}]
for item in items:
    print(item, "has type", type(item))
