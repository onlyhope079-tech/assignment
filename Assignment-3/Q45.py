# Q45: Write a program to demonstrate the use of append(), extend() and insert() methods.
# Assignment 3 - Q45: Demonstrate append(), extend() and insert()

numbers = [10, 20, 30]
print("Original list:", numbers)

numbers.append(40)
print("After append(40):", numbers)

numbers.extend([50, 60])
print("After extend([50, 60]):", numbers)

numbers.insert(1, 15)
print("After insert(1, 15):", numbers)
