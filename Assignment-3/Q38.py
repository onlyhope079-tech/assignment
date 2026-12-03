# Q38: Write a program to remove duplicate elements from a list.
# Assignment 3 - Q38: Remove duplicate elements from a list

numbers = [int(value) for value in input("Enter numbers separated by spaces: ").split()]
unique_numbers = []

for number in numbers:
    if number not in unique_numbers:
        unique_numbers.append(number)

print("List without duplicates:", unique_numbers)
