# Q29: Write a program to calculate the sum and average of all elements in a list.
# Assignment 3 - Q29: Find sum and average of list elements

numbers = [int(value) for value in input("Enter numbers separated by spaces: ").split()]

if numbers:
    total = sum(numbers)
    average = total / len(numbers)
    print("Sum:", total)
    print("Average:", average)
else:
    print("The list is empty.")
