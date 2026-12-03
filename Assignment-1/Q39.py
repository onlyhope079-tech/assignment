# Q39: Write a program to demonstrate the use of type() with string, list, tuple and dictionary variables.
collections = [[1, 2], (1, 2), {"a": 1}, {1, 2}]
for item in collections:
    print(item, type(item))
