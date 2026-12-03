# Q37: Write a program to find the second-largest element in a list.
# Assignment 3 - Q37: Find the second-largest distinct element

numbers = [int(value) for value in input("Enter numbers separated by spaces: ").split()]
unique_numbers = sorted(set(numbers), reverse=True)

if len(unique_numbers) >= 2:
    print("Second-largest element:", unique_numbers[1])
else:
    print("A second-largest distinct element does not exist.")
