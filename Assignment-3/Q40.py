# Q40: Write a program to find common elements between two lists. <PARSED TEXT FOR PAGE: 5 / 8>
first = [int(value) for value in input("Enter first list: ").split()]
second = [int(value) for value in input("Enter second list: ").split()]

# dict.fromkeys() removes duplicates without changing the original order.
common = list(dict.fromkeys(item for item in first if item in second))

print("Common elements:", common)
