# Q2: Write a program to find the maximum and minimum values from a given collection using built-in functions.
# Assignment 4 - Q2: Find maximum and minimum using max() and min()

numbers = [int(value) for value in input("Enter numbers separated by spaces: ").split()]

if numbers:
    print("Maximum:", max(numbers))
    print("Minimum:", min(numbers))
else:
    print("No numbers entered.")
