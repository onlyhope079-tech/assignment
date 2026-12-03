# Assignment 3 - Q40: Find common elements in two lists

first = [int(value) for value in input("Enter first list: ").split()]
second = [int(value) for value in input("Enter second list: ").split()]

common = []
for item in first:
    if item in second and item not in common:
        common.append(item)

print("Common elements:", common)
